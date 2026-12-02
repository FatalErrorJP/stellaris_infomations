#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from pathlib import Path

###############################################################################
# プロジェクトパス設定
###############################################################################
PROJECT_ROOT = Path(__file__).resolve().parents[2]
TMP_DIR = PROJECT_ROOT / 'tmp'
WEB_CONTENT_DIR = PROJECT_ROOT / 'web' / 'src' / 'content'
WEB_PUBLIC_JS_DIR = PROJECT_ROOT / 'web' / 'public' / 'js'

###############################################################################
# 共通設定
# GAME_BASE_DIR: Stellarisのディレクトリパス
# VERSION_FILE_NAME: Stellarisのバージョン情報の記載されているファイル名
# LOCALISATION_DIR: Stellarisの日本語ローカライズファイルのフォルダパス
###############################################################################
GAME_BASE_DIR = 'C:/Program Files (x86)/Steam/steamapps/common/Stellaris'
VERSION_FILE_NAME = 'launcher-settings.json'
LEADER_TRAIT_DIR = 'common/traits'
TECHNOLOGY_DIR = 'common/technology'
SCRIPTED_VARIABLES_DIR = 'common/scripted_variables'
INLINE_SCRIPTS_DIR = 'common/inline_scripts'
LOCALISATION_DIR = 'localisation/japanese'

###############################################################################
# 出力ファイル設定
###############################################################################
OUTPUT_LEADER_TRAIT_FILE = WEB_CONTENT_DIR / 'leader_traits.adoc'
OUTPUT_TECHNOLOGY_DOT_FILE = TMP_DIR / 'tech_tree.dot'
OUTPUT_TECHNOLOGY_JS_FILE = WEB_PUBLIC_JS_DIR / 'tech_tree_elements.js'