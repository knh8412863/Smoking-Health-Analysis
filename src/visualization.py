"""Visualization helpers for Korean text rendering."""

import os
import platform
import shutil
import subprocess
import warnings

import matplotlib.pyplot as plt
from matplotlib import font_manager


KOREAN_FONT_CANDIDATES = [
    "AppleGothic",
    "NanumGothic",
    "NanumBarunGothic",
    "Noto Sans CJK KR",
    "Noto Sans KR",
    "Malgun Gothic",
]


def _available_font_names():
    return {font.name for font in font_manager.fontManager.ttflist}


def _install_nanum_font_on_linux():
    if platform.system() != "Linux" or shutil.which("apt-get") is None:
        return

    command_prefix = []
    if os.geteuid() != 0 and shutil.which("sudo"):
        command_prefix = ["sudo"]

    subprocess.run(command_prefix + ["apt-get", "update"], check=False, stdout=subprocess.DEVNULL)
    subprocess.run(command_prefix + ["apt-get", "install", "-y", "fonts-nanum"], check=False, stdout=subprocess.DEVNULL)

    if shutil.which("fc-cache"):
        subprocess.run(["fc-cache", "-fv"], check=False, stdout=subprocess.DEVNULL)

    font_manager._load_fontmanager(try_read_cache=False)


def setup_korean_font(install_if_missing=True):
    """Set a Korean-capable matplotlib font and return the selected font name."""
    available_fonts = _available_font_names()

    for font_name in KOREAN_FONT_CANDIDATES:
        if font_name in available_fonts:
            plt.rcParams["font.family"] = font_name
            plt.rcParams["axes.unicode_minus"] = False
            return font_name

    if install_if_missing:
        _install_nanum_font_on_linux()
        available_fonts = _available_font_names()

        for font_name in KOREAN_FONT_CANDIDATES:
            if font_name in available_fonts:
                plt.rcParams["font.family"] = font_name
                plt.rcParams["axes.unicode_minus"] = False
                return font_name

    warnings.warn(
        "Korean font was not found. Install NanumGothic, Noto Sans CJK KR, "
        "or another Korean font if Korean text appears broken.",
        stacklevel=2,
    )
    plt.rcParams["axes.unicode_minus"] = False
    return None
