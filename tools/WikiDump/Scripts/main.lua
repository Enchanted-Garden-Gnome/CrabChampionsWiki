--[[
    WikiDump - a throwaway UE4SS mod that reads game data out of the running game.

    It loads every data asset (DA_*), blueprint (BP_*) and curve (FC_*) under /Game/Blueprint,
    walks each one's reflected properties and writes them as JSON lines. Then it dumps the
    defaults of every native CrabChampions class, every CrabChampions enum, and asks UE4SS to
    generate C++ headers for all loaded classes.

    Output folder: the OUTDIR file next to this script (one line, absolute path, trailing slash).
    Writes  assets.jsonl, native.jsonl, enums.jsonl, done.txt.  Logs "[WikiDump] ..." lines.
--]]
local LOGP = "[WikiDump] "
local function log(m) print(LOGP .. tostring(m) .. "\n") end

local function scriptDir()
    local src = (debug.getinfo(1, "S").source or ""):gsub("^@", ""):gsub("\\", "/")
    return src:match("^(.*/)") or "./"
end
local OUTDIR
do
    local f = io.open(scriptDir() .. "OUTDIR", "r")
    OUTDIR = f and f:read("*l") or nil
    if f then f:close() end
    if not OUTDIR then OUTDIR = scriptDir() end
end
log("output to " .. OUTDIR)

local assets = require("assetlist")

-------------------------------------------------------------------- JSON helpers
local function jstr(s)
    s = tostring(s)
    s = s:gsub('[%c"\\]', function(c)
        if c == '"' then return '\\"' elseif c == '\\' then return '\\\\'
        elseif c == '\n' then return '\\n' elseif c == '\r' then return '\\r' elseif c == '\t' then return '\\t'
        else return string.format('\\u%04x', c:byte()) end
    end)
    return '"' .. s .. '"'
end
local function jnum(n)
    if n ~= n then return '"NaN"' end
    if n == math.huge then return '"Inf"' end
    if n == -math.huge then return '"-Inf"' end
    if math.type and math.type(n) == "integer" then return tostring(n) end
    if n == math.floor(n) and math.abs(n) < 1e15 then return string.format("%d", n) end
    return string.format("%.9g", n)
end

-------------------------------------------------------------------- reflection walking
local ENGINE_OK = {
    CharacterMovementComponent = true, ProjectileMovementComponent = true,
    RotatingMovementComponent = true, CurveFloat = true, CurveBase = false,
}
local SKIP = { UberGraphFrame = true }
local NUMERIC = {
    IntProperty = 1, Int8Property = 1, Int16Property = 1, Int64Property = 1, UInt16Property = 1,
    UInt32Property = 1, UInt64Property = 1, FloatProperty = 1, DoubleProperty = 1, ByteProperty = 1,
}

local function ptype(p)
    local ok, t = pcall(function() return p:GetClass():GetFName():ToString() end)
    return ok and t or "?"
end

local function isValid(o)
    if o == nil then return false end
    local ok, v = pcall(function() return o:IsValid() end)
    return ok and v
end

local function classOk(cls)
    local ok, fn = pcall(function() return cls:GetFullName() end)
    if not ok then return false end
    if fn:find("/Script/CrabChampions%.") or fn:find(" /Game/") then return true end
    local name = cls:GetFName():ToString()
    return ENGINE_OK[name] or false
end

local visited = {}
local serializeValue, serializeObject, serializeStruct

local function addr(o)
    local ok, a = pcall(function() return o:GetAddress() end)
    return ok and a or tostring(o)
end

local function isInner(o, root)
    if not root then return false end
    local ra = addr(root)
    local ok, outer = pcall(function() return o:GetOuter() end)
    for _ = 1, 12 do
        if not ok or not isValid(outer) then return false end
        if addr(outer) == ra then return true end
        ok, outer = pcall(function() return outer:GetOuter() end)
    end
    return false
end

local function guess(v, depth, root)
    local t = type(v)
    if t == "number" then return jnum(v) end
    if t == "boolean" then return tostring(v) end
    if t == "string" then return jstr(v) end
    if t == "nil" then return "null" end
    local ok, fn = pcall(function() return v:GetFullName() end)
    if ok and fn then return jstr(fn) end
    ok, fn = pcall(function() return v:ToString() end)
    if ok and fn then return jstr(fn) end
    ok, fn = pcall(function() return v:get() end)
    if ok and fn ~= nil and fn ~= v then return guess(fn, depth, root) end
    return jstr(tostring(v))
end

local function objRef(o, depth, root)
    if not isValid(o) then return "null" end
    local fn = o:GetFullName()
    local a = addr(o)
    if depth < 7 and isInner(o, root) and not visited[a] then
        visited[a] = true
        return '{"$ref":' .. jstr(fn) .. ',"$obj":' .. serializeObject(o, depth + 1, root) .. '}'
    end
    return jstr(fn)
end

serializeStruct = function(stype, value, depth, root)
    if depth > 12 then return '"<deep>"' end
    local parts = {}
    local s = stype
    local guard = 0
    while isValid(s) and guard < 10 do
        guard = guard + 1
        s:ForEachProperty(function(p)
            local name = p:GetFName():ToString()
            local ok, out = pcall(function() return serializeValue(p, value[name], depth + 1, root) end)
            parts[#parts + 1] = jstr(name) .. ":" .. (ok and out or jstr("<err " .. tostring(out) .. ">"))
        end)
        local ok, sup = pcall(function() return s:GetSuperStruct() end)
        s = ok and sup or nil
    end
    return "{" .. table.concat(parts, ",") .. "}"
end

serializeValue = function(prop, value, depth, root)
    if value == nil then return "null" end
    local t = ptype(prop)
    if t == "BoolProperty" then
        if type(value) == "boolean" then return tostring(value) end
        return guess(value, depth, root)
    elseif NUMERIC[t] then
        if type(value) ~= "number" then return guess(value, depth, root) end
        if t == "ByteProperty" then
            local ok, nm = pcall(function()
                local e = prop:GetEnum()
                if not isValid(e) then return nil end
                return e:GetNameByValue(value):ToString()
            end)
            if ok and nm then return jstr(nm .. "=" .. value) end
        end
        return jnum(value)
    elseif t == "EnumProperty" then
        local ok, nm = pcall(function() return prop:GetEnum():GetNameByValue(value):ToString() end)
        if ok and nm then return jstr(nm .. "=" .. tostring(value)) end
        return guess(value, depth, root)
    elseif t == "StrProperty" or t == "NameProperty" or t == "TextProperty" then
        local ok, s = pcall(function() return value:ToString() end)
        return ok and jstr(s) or guess(value, depth, root)
    elseif t == "StructProperty" then
        return serializeStruct(prop:GetStruct(), value, depth + 1, root)
    elseif t == "ArrayProperty" then
        local inner = prop:GetInner()
        local parts = {}
        local n = value:GetArrayNum()
        for i = 1, n do
            local ok, out = pcall(function() return serializeValue(inner, value[i], depth + 1, root) end)
            parts[#parts + 1] = ok and out or jstr("<err " .. tostring(out) .. ">")
        end
        return "[" .. table.concat(parts, ",") .. "]"
    elseif t == "MapProperty" then
        local kp, vp
        pcall(function() kp = prop:GetKeyProp() end)
        pcall(function() vp = prop:GetValueProp() end)
        local parts = {}
        local ok, err = pcall(function()
            value:ForEach(function(k, v)
                local kv, vv = k, v
                pcall(function() kv = k:get() end)
                pcall(function() vv = v:get() end)
                local ks = kp and select(2, pcall(serializeValue, kp, kv, depth + 1, root)) or guess(kv, depth, root)
                local vs = vp and select(2, pcall(serializeValue, vp, vv, depth + 1, root)) or guess(vv, depth, root)
                parts[#parts + 1] = "[" .. tostring(ks) .. "," .. tostring(vs) .. "]"
            end)
        end)
        if not ok then return jstr("<map err " .. tostring(err) .. ">") end
        return '{"$map":[' .. table.concat(parts, ",") .. "]}"
    elseif t == "ObjectProperty" or t == "ClassProperty" or t == "WeakObjectProperty"
        or t == "LazyObjectProperty" or t == "InterfaceProperty" then
        local o = value
        if t == "WeakObjectProperty" or t == "InterfaceProperty" then
            pcall(function() o = value:Get() end)
        end
        local ok, out = pcall(objRef, o, depth, root)
        return ok and out or guess(value, depth, root)
    elseif t == "SoftObjectProperty" or t == "SoftClassProperty" then
        return guess(value, depth, root)
    elseif t == "DelegateProperty" or t == "MulticastInlineDelegateProperty"
        or t == "MulticastSparseDelegateProperty" or t == "MulticastDelegateProperty" then
        return '"<delegate>"'
    end
    return jstr("<" .. t .. "> " .. tostring(value))
end

serializeObject = function(o, depth, root)
    local parts = {}
    local cls = o:GetClass()
    local guard = 0
    while isValid(cls) and guard < 30 do
        guard = guard + 1
        if classOk(cls) then
            cls:ForEachProperty(function(p)
                local name = p:GetFName():ToString()
                if SKIP[name] then return end
                local ok, out = pcall(function() return serializeValue(p, o:GetPropertyValue(name), depth, root) end)
                parts[#parts + 1] = jstr(name) .. ":" .. (ok and out or jstr("<err " .. tostring(out) .. ">"))
            end)
        end
        local ok, sup = pcall(function() return cls:GetSuperStruct() end)
        cls = ok and sup or nil
    end
    return '{"$class":' .. jstr(o:GetClass():GetFullName()) .. (#parts > 0 and "," or "") .. table.concat(parts, ",") .. "}"
end

-- Blueprint-added components live in the class's SimpleConstructionScript, not on the CDO.
local function dumpSCS(cls)
    local parts = {}
    local c = cls
    local guard = 0
    while isValid(c) and guard < 10 do
        guard = guard + 1
        local ok = pcall(function()
            local scs = c:GetPropertyValue("SimpleConstructionScript")
            if not isValid(scs) then return end
            local nodes = scs:GetPropertyValue("AllNodes")
            for i = 1, nodes:GetArrayNum() do
                local node = nodes[i]
                if isValid(node) then
                    local tmpl = node:GetPropertyValue("ComponentTemplate")
                    if isValid(tmpl) and classOk(tmpl:GetClass()) then
                        visited = {}
                        parts[#parts + 1] = jstr(tmpl:GetFName():ToString()) .. ":" .. serializeObject(tmpl, 1, tmpl)
                    end
                end
            end
        end)
        local okS, sup = pcall(function() return c:GetSuperStruct() end)
        c = okS and sup or nil
        if c and not tostring(c:GetFullName()):find(" /Game/") then break end
    end
    return "{" .. table.concat(parts, ",") .. "}"
end

-------------------------------------------------------------------- phases
local out = io.open(OUTDIR .. "assets.jsonl", "w")
if not out then log("ERROR cannot open output file in " .. OUTDIR) return end

local idx = 0
local BATCH = 8

local function phaseNative()
    log("phase: native classes and enums")
    local nat = io.open(OUTDIR .. "native.jsonl", "w")
    local en = io.open(OUTDIR .. "enums.jsonl", "w")
    local classes, enums = {}, {}
    ForEachUObject(function(obj)
        local ok, fn = pcall(function() return obj:GetFullName() end)
        if ok and fn then
            if fn:match("^Class /Script/CrabChampions%.") then classes[#classes + 1] = obj
            elseif fn:match("^Enum /Script/CrabChampions%.") or fn:match("^UserDefinedEnum /Game/") then enums[#enums + 1] = obj end
        end
    end)
    for _, cls in ipairs(classes) do
        local ok, line = pcall(function()
            local cdo = cls:GetCDO()
            visited = {}
            local sup = ""
            pcall(function() sup = cls:GetSuperStruct():GetFullName() end)
            return '{"class":' .. jstr(cls:GetFullName()) .. ',"super":' .. jstr(sup) .. ',"data":' .. serializeObject(cdo, 0, cdo) .. "}"
        end)
        nat:write((ok and line or ('{"class":' .. jstr(cls:GetFullName()) .. ',"error":' .. jstr(line) .. "}")) .. "\n")
    end
    nat:close()
    for _, e in ipairs(enums) do
        local parts = {}
        pcall(function()
            e:ForEachName(function(name, value)
                parts[#parts + 1] = "[" .. jstr(name:ToString()) .. "," .. jnum(value) .. "]"
            end)
        end)
        en:write('{"enum":' .. jstr(e:GetFullName()) .. ',"values":[' .. table.concat(parts, ",") .. "]}\n")
    end
    en:close()
    log("native classes: " .. #classes .. ", enums: " .. #enums)
    ExecuteInGameThreadWithDelay(500, function()
        log("phase: headers")
        pcall(GenerateUHTCompatibleHeaders)
        pcall(GenerateSDK)
        local d = io.open(OUTDIR .. "done.txt", "w")
        if d then d:write("done\n") d:close() end
        log("DONE")
    end)
end

local function step()
    local n = 0
    while idx < #assets and n < BATCH do
        idx = idx + 1
        n = n + 1
        local path = assets[idx]
        local name = path:match("[^/]+$")
        local isBP = name:sub(1, 3) == "BP_"
        local objPath = path .. "." .. name .. (isBP and "_C" or "")
        local ok, line = pcall(function()
            local obj = nil
            pcall(function() obj = LoadAsset(objPath) end)
            if not isValid(obj) then pcall(function() obj = StaticFindObject(objPath) end) end
            if not isValid(obj) then return '{"path":' .. jstr(path) .. ',"error":"not loaded"}' end
            visited = {}
            if isBP then
                local cdo = obj:GetCDO()
                local sup = ""
                pcall(function() sup = obj:GetSuperStruct():GetFullName() end)
                local data = serializeObject(cdo, 0, cdo)
                local scs = dumpSCS(obj)
                return '{"path":' .. jstr(path) .. ',"kind":"bp","class":' .. jstr(obj:GetFullName()) .. ',"super":' .. jstr(sup)
                    .. ',"data":' .. data .. ',"components":' .. scs .. "}"
            end
            return '{"path":' .. jstr(path) .. ',"kind":"asset","data":' .. serializeObject(obj, 0, obj) .. "}"
        end)
        out:write((ok and line or ('{"path":' .. jstr(path) .. ',"error":' .. jstr(line) .. "}")) .. "\n")
    end
    out:flush()
    if idx % 80 < BATCH then log("assets " .. idx .. "/" .. #assets) end
    if idx < #assets then
        ExecuteInGameThreadWithDelay(10, step)
    else
        out:close()
        log("assets done")
        ExecuteInGameThreadWithDelay(200, phaseNative)
    end
end

-- Start once the engine has a player controller (the game reached its first map).
local tries = 0
local function waitStart()
    tries = tries + 1
    local pc = nil
    pcall(function() pc = FindFirstOf("PlayerController") end)
    if isValid(pc) or tries > 60 then
        log("starting (tries=" .. tries .. ")")
        ExecuteInGameThreadWithDelay(3000, step)
    else
        ExecuteInGameThreadWithDelay(1000, waitStart)
    end
end
ExecuteInGameThreadWithDelay(2000, waitStart)
log("loaded, " .. #assets .. " assets queued")
