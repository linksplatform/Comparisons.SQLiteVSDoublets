#!/usr/bin/env bash
set -euo pipefail

# An unhandled CLR error should be reported on stderr without a core dump.
ulimit -c 0
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT

cat > "$work/Probe.csproj" <<'PROJECT'
<Project Sdk="Microsoft.NET.Sdk">
  <PropertyGroup>
    <OutputType>Exe</OutputType>
    <TargetFramework>net11.0</TargetFramework>
  </PropertyGroup>
  <ItemGroup>
    <PackageReference Include="Platform.Data.Doublets" Version="1.0.1" />
    <PackageReference Include="Platform.Collections.Methods" Version="$(CollectionsMethodsVersion)" />
  </ItemGroup>
</Project>
PROJECT

cat > "$work/Program.cs" <<'PROGRAM'
using Platform.Data.Doublets.Memory.United.Generic;
using Platform.Memory;

using var links = new UnitedMemoryLinks<uint>(new HeapResizableDirectMemory());
PROGRAM

for version in 0.7.3 1.0.0; do
  echo "Platform.Collections.Methods $version"
  dotnet build "$work/Probe.csproj" -p:CollectionsMethodsVersion="$version" --nologo
  if dotnet "$work/bin/Debug/net11.0/Probe.dll" > "$work/run.log" 2>&1; then
    test "$version" = 0.7.3
  else
    cat "$work/run.log"
    test "$version" = 1.0.0
    grep -F 'System.TypeLoadException' "$work/run.log" > /dev/null
    grep -F 'AbsoluteCircularDoublyLinkedListMethods' "$work/run.log" > /dev/null
  fi
done
