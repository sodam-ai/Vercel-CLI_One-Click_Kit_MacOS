#!/bin/zsh -f
cd -P -- "${0:A:h}" || exit 1
export PATH="/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin"
for py in /opt/homebrew/bin/python3 /usr/local/bin/python3 /Library/Frameworks/Python.framework/Versions/Current/bin/python3 /usr/bin/python3; do
  [[ -x "$py" ]] || continue
  if [[ "$py" == /usr/bin/python3 ]] && ! /usr/bin/xcode-select -p >/dev/null 2>&1; then continue; fi
  if "$py" -I -B -c 'import sys; sys.exit(sys.version_info < (3,9))'; then
    exec "$py" -I -B "$PWD/kit.py" "$@"
  fi
done
echo "Python 3.9 이상이 필요합니다. 사용안내.txt의 준비 항목을 확인하세요."
read -r "?Enter를 누르면 닫힙니다."
