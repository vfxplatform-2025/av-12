#!/bin/bash
set -e

VERSION=12.0.0
ARCHIVE=PyAV-${VERSION}.tar.gz
URL=https://github.com/PyAV-Org/PyAV/archive/refs/tags/v${VERSION}.tar.gz

mkdir -p source
cd source

if [ ! -f $ARCHIVE ]; then
    wget $URL -O $ARCHIVE
fi

rm -rf PyAV-${VERSION}
tar xf $ARCHIVE
echo "✅ PyAV ${VERSION} source ready"

