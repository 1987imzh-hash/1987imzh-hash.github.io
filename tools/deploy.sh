#!/usr/bin/env bash
# 저장소가 만들어진 뒤 한 번에 배포하는 스크립트.
# 사용: bash tools/deploy.sh
set -euo pipefail

cd "$(dirname "$0")/.."
REPO="1987imzh-hash/1987imzh-hash.github.io"
BRANCH="main"

if ! gh repo view "$REPO" >/dev/null 2>&1; then
  echo "저장소 $REPO 가 아직 없습니다."
  echo "1) https://github.com/new 에서 Repository name을 '1987imzh-hash.github.io', Public으로 생성"
  echo "2) 다시 실행: bash tools/deploy.sh"
  exit 1
fi

# 빌드 산출물 최신화
python3 tools/build.py

if [ ! -d .git ]; then
  git init -b "$BRANCH"
fi
git add -A
if ! git diff --cached --quiet; then
  git -c user.name="1987imzh-hash" \
      -c user.email="1987imzh-hash@users.noreply.github.com" \
      commit -m "feat: 가성비 데스크 셋업 비교 가이드 첫 배포"
fi
if ! git remote get-url origin >/dev/null 2>&1; then
  git remote add origin "https://github.com/$REPO.git"
fi
git push -u origin "$BRANCH"

# GitHub Pages 활성화 (이미 켜져 있으면 PUT으로 갱신)
if ! gh api -X POST "repos/$REPO/pages" \
      -f "source[branch]=$BRANCH" -f "source[path]=/" >/dev/null 2>&1; then
  gh api -X PUT "repos/$REPO/pages" \
      -f "source[branch]=$BRANCH" -f "source[path]=/" >/dev/null 2>&1 || {
    echo "Pages 자동 활성화에 실패했습니다. 저장소 Settings → Pages에서"
    echo "Source: Deploy from a branch, Branch: main / (root) 를 선택하세요."
  }
fi

echo "배포 트리거 완료. 20~60초 뒤 확인: https://1987imzh-hash.github.io/"
