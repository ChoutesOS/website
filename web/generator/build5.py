#!/usr/bin/env python3
"""Builds choutes.com for Choutes Project: build5.py [OUT]."""
import pathlib
_here = pathlib.Path(__file__).parent
__file__ = str(_here / "_head.py")
exec(compile((_here / "_head.py").read_text(), "_head.py", "exec"))
exec(compile((_here / "_pages.py").read_text(), "_pages.py", "exec"))
