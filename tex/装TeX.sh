#!/bin/bash
# 安装 TikZ 所需的最小 TeX 环境（含中文）
set -u
export DEBIAN_FRONTEND=noninteractive
echo "=== apt update ==="
apt-get update -qq 2>&1 | tail -2
echo "=== 安装 texlive + 中文支持 ==="
apt-get install -y -qq \
  texlive-latex-base texlive-latex-recommended texlive-pictures texlive-latex-extra \
  texlive-lang-chinese texlive-xetex fonts-noto-cjk poppler-utils 2>&1 | tail -5
echo "=== 版本 ==="
xelatex --version 2>/dev/null | head -2 || echo "xelatex 缺"
pdftoppm -v 2>&1 | head -2
fc-list :lang=zh | head -3
