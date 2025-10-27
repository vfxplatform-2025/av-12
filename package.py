# -*- coding: utf-8 -*-
name = "av"
version = "12.0.0"

authors = ["PyAV Developers", "M83"]
description = "Pythonic bindings for FFmpeg"

requires = [ "ffmpeg-6.1.1", "numpy", ]
build_requires = [ "python-3.13.2", "cython",]

build_command = "python {root}/rezbuild.py {install}"

def commands():
    env.PYTHONPATH.append("{root}/lib/python{env.PYTHON_MAJOR_VERSION}.{env.PYTHON_MINOR_VERSION}/site-packages")

