#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import glob
import os
import re

from src.settings import settings


class Localisations:
    __data: dict = {}

    @staticmethod
    def get_data() -> dict:
        """
        ローカライズファイルの辞書データを返す
        :return: ローカライズファイルの辞書データ
        """
        if not Localisations.__data:
            Localisations.__read_all()
        return Localisations.__data

    @staticmethod
    def get_value(key: str, _visited: frozenset = frozenset()) -> str:
        """
        ローカライズファイルのキー名を元に、valueを返す
        $xxxxx$なととキー名を間接参照しているケースについては、参照先まで遡って取得するようにする
        :param key: キー名
        :param _visited: 循環参照防止用の展開済みキー集合（内部利用）
        :return: value
        """
        key = key.strip('"')
        lower_key = key.lower()
        data = Localisations.get_data()

        # すでに展開経路上で出現したキーなら循環参照とみなして打ち切る
        if lower_key in _visited:
            return key

        if lower_key in data:
            next_visited = _visited | {lower_key}
            target = data[lower_key]
        else:
            next_visited = _visited
            target = key

        # '$' で囲まれた間接参照を左から1つずつ展開する
        if '$' in target:
            top, sep1, tmp = target.partition('$')
            if sep1 and '$' in tmp:
                mid, _, end = tmp.partition('$')
                # パイプ記号（$VAL|0%$ など）が付いている場合はキー部分のみ抽出するなら以下を有効化
                # mid_key = mid.split('|')[0]
                return (
                    top
                    + Localisations.get_value(mid, next_visited)
                    + Localisations.get_value(end, _visited)
                )

        return target

    @staticmethod
    def get_modifier_value(key: str) -> str:
        """
        modifierの名前を元に、日本語名を返す
        :param key: キー名
        :return: value
        """
        return Localisations.get_value('mod_' + key)

    @staticmethod
    def __read_all() -> None:
        dir = os.path.join(settings.GAME_BASE_DIR, settings.LOCALISATION_DIR)
        files = glob.glob('*.yml', root_dir=dir)
        for file in files:
            Localisations.__read(os.path.join(dir, file))

    @staticmethod
    def __read(file: str) -> None:
        with open(file, encoding='utf_8_sig') as rf:
            for line in rf:
                if not line:  # EOF
                    break

                # 読み込んだ内容から、コメント行と改行を削除する
                line = line.split('#')[0].strip()
                if not line:
                    continue

                # key,valueに分ける
                data = re.split(r':\d*', line, 1)
                if len(data) > 1 and data[1]:
                    key = data[0].strip().lower()
                    parts = data[1].strip().split('"')
                    if len(parts) > 1:
                        value = parts[1]
                        # 大文字・小文字を揃えて自己参照を弾く
                        if key != value.strip('$').lower():
                            Localisations.__data[key] = value