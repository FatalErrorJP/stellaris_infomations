#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import glob
import os
from typing import TextIO

from src.parser.technology_parser import TechnologyParser
from src.readfile.version import Version
from src.settings import settings, templates
from src.vo.technology import Technology


def main() -> None:
    technologies = _read_file()
    _write_dot_file(technologies)
    _write_js_file(technologies)


def _read_file() -> list[Technology]:
    technology_dir = os.path.join(settings.GAME_BASE_DIR, settings.TECHNOLOGY_DIR)
    files = glob.glob('*.txt', root_dir=technology_dir)

    technology_list = []
    for file in files:
        file_path = os.path.join(technology_dir, file)
        print("=====" + file_path)

        parser = TechnologyParser()
        technologies = parser.parse_file(file_path)
        technology_list.extend(technologies)

        for technology in technologies:
            if technology.extra_properties:
                print([technology.obj_id, technology.extra_properties])

    return technology_list


def _write_dot_file(technologies: list[Technology]) -> None:
    output_file = settings.OUTPUT_TECHNOLOGY_DOT_FILE
    output_file.parent.mkdir(parents=True, exist_ok=True)

    with open(output_file, 'w', encoding='utf-8') as wf:
        wf.writelines(templates.TEMPLATE_TECHNOLOGY_HEADER.format(version=Version.get_version()))
        _write_dot_data(wf, technologies)
        wf.writelines(templates.TEMPLATE_TECHNOLOGY_FOOTER)


def _write_dot_data(wf: TextIO, technologies: list[Technology]) -> None:
    # ノード
    for i in range(0, 10):
        for technology in technologies:
            if str(i) == technology.tier:
                wf.writelines(templates.TEMPLATE_TECHNOLOGY_DATA_1.format(
                    key=technology.obj_id,
                    name=technology.name,
                    area=technology.area,
                    category=technology.category,
                    tier=technology.tier,
                    cost=technology.cost,
                    weight=technology.weight,
                    weight_modifier=technology.weight_modifier,
                    prerequisites=technology.prerequisites,
                    color=technology.color,
                    potential=technology.potential,
                ))

    # ノード間の繋がり
    for i in range(0, 10):
        for technology in technologies:
            if str(i) == technology.tier:
                if technology._prerequisites:
                    for technology_prerequisites in technology._prerequisites.split('\n'):
                        for prerequisite in technology_prerequisites.strip().replace('"', '').split(' '):
                            if prerequisite in ['OR', '=', '{', '}']:
                                continue
                            wf.writelines(templates.TEMPLATE_TECHNOLOGY_DATA_2.format(
                                key1=prerequisite.strip(),
                                key2=technology.obj_id,
                            ))


def _write_js_file(technologies: list[Technology]) -> None:
    output_file = settings.OUTPUT_TECHNOLOGY_JS_FILE
    output_file.parent.mkdir(parents=True, exist_ok=True)

    with open(output_file, 'w', encoding='utf-8') as wf:
        wf.writelines(templates.TEMPLATE_TECHNOLOGY_JS_HEADER.format(version=Version.get_version()))
        _write_js_data(wf, technologies)
        wf.writelines(templates.TEMPLATE_TECHNOLOGY_JS_FOOTER)


def _write_js_data(wf: TextIO, technologies: list[Technology]) -> None:
    # ノード
    for i in range(0, 10):
        for technology in technologies:
            if str(i) == technology.tier:
                wf.writelines(templates.TEMPLATE_TECHNOLOGY_JS_DATA_1.format(
                    key=technology.obj_id,
                    name=technology.name,
                    area=technology.area,
                    category=technology.category,
                    tier=technology.tier,
                    cost=technology.cost or '0',
                    weight=technology.weight or '0',
                    weight_modifier=technology.weight_modifier2,
                    prerequisites=technology.prerequisites2,
                    color=technology._area or '',
                    potential=technology.potential2,
                ))

    # ノード間の繋がり
    for i in range(0, 10):
        for technology in technologies:
            if str(i) == technology.tier:
                if technology._prerequisites:
                    for technology_prerequisites in technology._prerequisites.split('\n'):
                        for prerequisite in technology_prerequisites.strip().replace('"', '').split(' '):
                            if prerequisite in ['OR', '=', '{', '}']:
                                continue
                            wf.writelines(templates.TEMPLATE_TECHNOLOGY_JS_DATA_2.format(
                                key1=prerequisite.strip(),
                                key2=technology.obj_id,
                            ))


if __name__ == "__main__":
    main()