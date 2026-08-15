#!/bin/sh
set -eu

if [ "$#" -ne 1 ]; then
  echo "用法: $0 /path/to/deepseek-harness" >&2
  exit 2
fi

plugin_dir=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)
harness_dir=$1
patch_file="$plugin_dir/patches/harness-settings-namespace.patch"
target_file="$harness_dir/packages/host/apiproxy/src/api-proxy.ts"

if [ ! -f "$target_file" ]; then
  echo "未找到 Harness 文件: $target_file" >&2
  exit 1
fi

if grep -q "'dsh-system-notify'" "$target_file"; then
  echo "兼容补丁已存在，无需重复应用。"
  exit 0
fi

git -C "$harness_dir" apply --check "$patch_file"
git -C "$harness_dir" apply "$patch_file"
echo "已应用 dsh-system-notify 设置命名空间兼容补丁。"
