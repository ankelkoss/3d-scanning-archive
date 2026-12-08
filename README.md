# Архив проектов 3D-сканирования

> **Начните здесь: [ARCHIVE-GUIDE.md](ARCHIVE-GUIDE.md)** — что где лежит, откуда взято, зачем нужно, как восстановить и проверить.

Этот репозиторий — обзорный каталог форков и сохранённых материалов для разработки портативного 3D‑сканера зданий, промышленных объектов, тоннелей, бункеров и других сложных локаций.

Период архивации и проверок: 2–9 декабря 2026 года. Владелец архива: [ankelkoss](https://github.com/ankelkoss).

## Принципы

- Исходные ветки авторов не изменяются.
- Отсутствующие ветки и теги добавляются только без перезаписи пользовательских refs.
- Уникальные крупные материалы сохраняются в Releases соответствующих форков.
- Неизменённые общедоступные сторонние датасеты, библиотеки и публикации не дублируются; авторские модификации и перепакованные варианты сохраняются.
- Материалы без явного разрешения на публичное перераспространение сохраняются только в отдельном приватном архиве; в публичном каталоге остаются ссылки, статусы и метаданные.
- Контроль целостности выполняется сравнением refs, размеров и SHA‑256.

## Как пользоваться архивом

- Начните с таблицы ниже: в каждой строке указаны назначение проекта, оригинал, архивный форк и состав refs.
- Для воспроизводимой загрузки используйте `git clone --recurse-submodules`; соответствие уникальных submodules и форков приведено в разделе «Уникальные зависимости».
- Крупные материалы лежат не в Git-истории, а в Releases соответствующего форка. Рядом с файлами публикуются сопроводительные assets: `<файл>.sha256` или `<файл>.manifest.json` с контрольными суммами, `<файл>.parts.sha256` для разделённых файлов и `<файл>.RESTORE.md` с инструкцией по сборке.
- Машиночитаемый снимок исходных веток, тегов, commit SHA, релизов и submodules находится в [archive-index.json](archive-index.json).
- Фактические результаты проверки форков, refs, Releases, размеров и SHA‑256 находятся в [integrity-report.json](integrity-report.json).
- Решения по найденным внешним датасетам, моделям и документации перечислены в [external-materials.md](external-materials.md).
- Общий репозиторий хранит только каталог и инструкции. Исходный код остаётся в форках, а бинарные материалы — в Releases связанных проектов.

## Что где хранится

| Содержимое | Место | Зачем |
|---|---|---|
| Исходный код и история | Форк одноимённого проекта | Сохраняется связь GitHub Fork и авторская история |
| Дополнительные ветки/теги | Тот же форк, без перезаписи пользовательских refs | Воспроизводимость конкретных вариантов проекта |
| Уникальные бинарные материалы | Releases соответствующего форка | Не раздувать Git-историю и сохранить большие файлы |
| Контрольные суммы и восстановление | Assets того же Release | Проверка целостности и сборка разделённых файлов |
| Каталог, связи и ограничения | Этот репозиторий | Быстро понять, что куда относится и как восстановить |

## Сводка

- Проанализировано: 106 публичных репозиториев HKU‑MARS и автора R3LIVE, плюс непосредственно связанные зависимости и аппаратные проекты.
- Отобрано и сохранено: 69 репозиториев (1 существовавший форк и 68 новых).
- Проверено: 163 upstream-ветки и 109 тегов; пропусков и расхождений нет.
- Проверено 11 целевых Releases (на 3 декабря).
- Дополнительно сохранено 40 уникальных исходных файлов общим объёмом 77 102 475 026 байт; с checksum/metadata assets загружено 77 102 494 353 байта (на 3 декабря).
- На 9 декабря в публичных форках: 12 Releases, из них 8 с файлами; 41 исходный файл на 77 103 379 418 байт, вместе с сопроводительными — 157 assets на 77 103 400 227 байт (добавлен `fmt.zip` в `IPC`).
- В отдельном приватном архиве сохранено ещё 49 файлов общим объёмом 42 367 938 333 байт в 12 Releases; повторно проверены 61 data assets, ошибок размера или SHA‑256 нет.
- Для 108 внешних ссылок в 40 проектах зафиксированы итоговые статусы: 14 `authentication-required`, 20 `downloaded`, 4 `duplicate`, 22 `metadata-only`, 1 `partially-downloaded`, 7 `stored-in-drive`, 40 `unavailable`.
- Итоговая проверка целостности: пройдена.

## Каталог

### 3D-реконструкция

| Проект | Назначение и ценность | Оригинал | Форк | Лицензия | Ветки / теги | Releases |
|---|---|---|---|---|---:|---:|
| GS-SDF | LiDAR-augmented Gaussian Splatting и neural SDF для геометрически согласованной реконструкции. | [original](https://github.com/hku-mars/GS-SDF) | [archive](https://github.com/ankelkoss/GS-SDF) | GPL-2.0 | 2 / 1 | 0 |
| ImMesh | Немедленная локализация и построение полигональной сетки по LiDAR. | [original](https://github.com/hku-mars/ImMesh) | [archive](https://github.com/ankelkoss/ImMesh) | не указана | 1 / 0 | 0 |
| ImMesh_release | Авторский репозиторий демонстрационных результатов ImMesh: изображения, GIF и материалы публикации. | [original](https://github.com/ziv-lin/ImMesh_release) | [archive](https://github.com/ankelkoss/ImMesh_release) | не указана | 1 / 0 | 0 |
| M2Mapping | Нейронная реконструкция поверхности и рендеринг для LiDAR‑visual систем. | [original](https://github.com/hku-mars/M2Mapping) | [archive](https://github.com/ankelkoss/M2Mapping) | GPL-2.0 | 1 / 0 | 0 |
| Mesh-Learner | Обучаемое текстурирование mesh сферическими гармониками. | [original](https://github.com/hku-mars/Mesh-Learner) | [archive](https://github.com/ankelkoss/Mesh-Learner) | GPL-2.0 | 1 / 0 | 1 |
| SpaRV | Sparse Radiance Voxels для LiDAR‑visual mapping и rendering. Код ещё не опубликован: есть только описание. | [original](https://github.com/hku-mars/SpaRV) | [archive](https://github.com/ankelkoss/SpaRV) | GPL-3.0 | 1 / 0 | 0 |

### Аппаратные платформы

| Проект | Назначение и ценность | Оригинал | Форк | Лицензия | Ветки / теги | Releases |
|---|---|---|---|---|---:|---:|
| lidar_car_platfrom | CAD и печатаемые детали много-LiDAR платформы на UGV. | [original](https://github.com/hku-mars/lidar_car_platfrom) | [archive](https://github.com/ankelkoss/lidar_car_platfrom) | не указана | 1 / 0 | 0 |
| LIV_handhold | Синхронизированная handheld/UAV LiDAR‑camera платформа FAST‑LIVO с CAD, STM32 и драйверами. | [original](https://github.com/xuankuzcr/LIV_handhold) | [archive](https://github.com/ankelkoss/LIV_handhold) | GPL-3.0 | 1 / 0 | 0 |
| LIV_handhold_2 | LIV‑Eye: недорогой портативный LiDAR–IMU–камера 3D‑сенсор. | [original](https://github.com/hku-mars/LIV_handhold_2) | [archive](https://github.com/ankelkoss/LIV_handhold_2) | GPL-2.0 | 1 / 0 | 0 |
| Livox_handheld | CAD, STEP, SolidWorks и STL портативного сканера на Livox MID‑40. | [original](https://github.com/hku-mars/Livox_handheld) | [archive](https://github.com/ankelkoss/Livox_handheld) | GPL-2.0 | 1 / 0 | 0 |
| My_solidworks | Исходные SolidWorks-модели автора R3LIVE, включая дополнительные детали сверх Livox_handheld. | [original](https://github.com/ziv-lin/My_solidworks) | [archive](https://github.com/ankelkoss/My_solidworks) | не указана | 1 / 0 | 0 |
| PULSAR | CAD, электроника и прошивка самовращающегося LiDAR-дрона с расширенным обзором. | [original](https://github.com/hku-mars/PULSAR) | [archive](https://github.com/ankelkoss/PULSAR) | GPL-2.0 | 1 / 0 | 0 |
| rxlive_handheld | CAD/STL портативного устройства для R2LIVE, R3LIVE и сбора датасета. | [original](https://github.com/ziv-lin/rxlive_handheld) | [archive](https://github.com/ankelkoss/rxlive_handheld) | не указана | 1 / 0 | 0 |
| SUPER-Hardware | STEP, электроника и конструкция высокоскоростной автономной платформы. | [original](https://github.com/hku-mars/SUPER-Hardware) | [archive](https://github.com/ankelkoss/SUPER-Hardware) | MIT | 1 / 0 | 0 |
| UMI-3D-Hardware | BOM, CAD/STL, wiring и ROS-драйверы портативного UMI‑3D сенсора. | [original](https://github.com/Physical-Intelligence-Laboratory/UMI-3D-Hardware) | [archive](https://github.com/ankelkoss/UMI-3D-Hardware) | Apache-2.0 | 1 / 1 | 1 |

### Библиотеки

| Проект | Назначение и ценность | Оригинал | Форк | Лицензия | Ветки / теги | Releases |
|---|---|---|---|---|---:|---:|
| ikd-Tree | Инкрементальное k-d дерево для быстрых операций с облаками точек. | [original](https://github.com/hku-mars/ikd-Tree) | [archive](https://github.com/ankelkoss/ikd-Tree) | GPL-2.0 | 2 / 3 | 0 |
| IKFoM | Инструментарий iterated Kalman filter, используемый в системах LIO. | [original](https://github.com/hku-mars/IKFoM) | [archive](https://github.com/ankelkoss/IKFoM) | GPL-2.0 | 2 / 0 | 0 |

### Датасеты

| Проект | Назначение и ценность | Оригинал | Форк | Лицензия | Ветки / теги | Releases |
|---|---|---|---|---|---:|---:|
| r3live_dataset | Описание и лицензия 14 ROS Bag последовательностей R3LIVE в сложных и вырожденных сценах. | [original](https://github.com/ziv-lin/r3live_dataset) | [archive](https://github.com/ankelkoss/r3live_dataset) | не указана | 1 / 0 | 1 |
| UMI-3D-Dataset | Каталог датасетов и моделей UMI‑3D для обучения и воспроизводимости. | [original](https://github.com/Physical-Intelligence-Laboratory/UMI-3D-Dataset) | [archive](https://github.com/ankelkoss/UMI-3D-Dataset) | MIT | 1 / 0 | 0 |

### Демонстрационные материалы

| Проект | Назначение и ценность | Оригинал | Форк | Лицензия | Ветки / теги | Releases |
|---|---|---|---|---|---:|---:|
| r3live_preview | Ссылки и описание уникальных цветных point-cloud карт и mesh результатов R3LIVE. | [original](https://github.com/ziv-lin/r3live_preview) | [archive](https://github.com/ankelkoss/r3live_preview) | не указана | 1 / 0 | 0 |

### Документация

| Проект | Назначение и ценность | Оригинал | Форк | Лицензия | Ветки / теги | Releases |
|---|---|---|---|---|---:|---:|
| SLAM-HKU-MaRS-LAB | Навигационный каталог SLAM-разработок лаборатории HKU‑MARS. | [original](https://github.com/hku-mars/SLAM-HKU-MaRS-LAB) | [archive](https://github.com/ankelkoss/SLAM-HKU-MaRS-LAB) | не указана | 1 / 0 | 0 |

### Драйверы

| Проект | Назначение и ценность | Оригинал | Форк | Лицензия | Ветки / теги | Releases |
|---|---|---|---|---|---:|---:|
| livox_ros_driver_for_R2LIVE | Уникально модифицированный Livox ROS driver с временной синхронизацией для R2LIVE. | [original](https://github.com/ziv-lin/livox_ros_driver_for_R2LIVE) | [archive](https://github.com/ankelkoss/livox_ros_driver_for_R2LIVE) | NOASSERTION | 1 / 0 | 0 |
| PULSAR_PX4 | Уникальная PX4-прошивка аппаратной платформы PULSAR. | [original](https://github.com/lawrence-cn/PULSAR_PX4) | [archive](https://github.com/ankelkoss/PULSAR_PX4) | BSD-3-Clause | 1 / 1 | 0 |

### Инструменты

| Проект | Назначение и ценность | Оригинал | Форк | Лицензия | Ветки / теги | Releases |
|---|---|---|---|---|---:|---:|
| mapping_eval | Дополнительные материалы статьи LVBA (PDF). Кода оценки карт в репозитории нет. | [original](https://github.com/hku-mars/mapping_eval) | [archive](https://github.com/ankelkoss/mapping_eval) | не указана | 1 / 0 | 0 |

### Калибровка

| Проект | Назначение и ценность | Оригинал | Форк | Лицензия | Ветки / теги | Releases |
|---|---|---|---|---|---:|---:|
| FAST-Calib | Практическая внешняя калибровка LiDAR–камера. | [original](https://github.com/hku-mars/FAST-Calib) | [archive](https://github.com/ankelkoss/FAST-Calib) | GPL-2.0 | 2 / 0 | 0 |
| LiDAR_IMU_Init | Надёжная начальная оценка и калибровка связки LiDAR–IMU. | [original](https://github.com/hku-mars/LiDAR_IMU_Init) | [archive](https://github.com/ankelkoss/LiDAR_IMU_Init) | GPL-2.0 | 1 / 1 | 1 |
| livox_camera_calib | Автоматическая targetless-калибровка Livox LiDAR и камеры. | [original](https://github.com/hku-mars/livox_camera_calib) | [archive](https://github.com/ankelkoss/livox_camera_calib) | GPL-2.0 | 1 / 0 | 0 |
| mlcc | Быстрая внешняя калибровка нескольких LiDAR и камер. | [original](https://github.com/hku-mars/mlcc) | [archive](https://github.com/ankelkoss/mlcc) | GPL-2.0 | 1 / 0 | 0 |
| multi_lidar_calib | Заготовка репозитория по калибровке нескольких LiDAR: кроме заголовка в README ничего нет. | [original](https://github.com/hku-mars/multi_lidar_calib) | [archive](https://github.com/ankelkoss/multi_lidar_calib) | не указана | 1 / 0 | 0 |

### Картографирование

| Проект | Назначение и ценность | Оригинал | Форк | Лицензия | Ветки / теги | Releases |
|---|---|---|---|---|---:|---:|
| BDM | Компактная boundary-карта занятости для крупномасштабных сцен. Кода в репозитории нет: выдаётся по запросу, только для академического использования. | [original](https://github.com/hku-mars/BDM) | [archive](https://github.com/ankelkoss/BDM) | GPL-3.0 | 1 / 0 | 0 |
| D-Map | Высокодетальная карта занятости для современных LiDAR. | [original](https://github.com/hku-mars/D-Map) | [archive](https://github.com/ankelkoss/D-Map) | GPL-2.0 | 1 / 0 | 0 |
| MultiMap | Адаптивное многомасштабное картографирование для DALIO. | [original](https://github.com/hku-mars/MultiMap) | [archive](https://github.com/ankelkoss/MultiMap) | GPL-3.0 | 1 / 0 | 0 |
| ROG-Map | Robocentric occupancy grid для больших сцен и высокодетального LiDAR. | [original](https://github.com/hku-mars/ROG-Map) | [archive](https://github.com/ankelkoss/ROG-Map) | GPL-3.0 | 1 / 0 | 0 |
| VoxelMap | Вероятностная адаптивная voxel-карта для LiDAR odometry. | [original](https://github.com/hku-mars/VoxelMap) | [archive](https://github.com/ankelkoss/VoxelMap) | не указана | 1 / 0 | 0 |

### Обработка облаков

| Проект | Назначение и ценность | Оригинал | Форк | Лицензия | Ветки / теги | Releases |
|---|---|---|---|---|---:|---:|
| M-detector | Микросекундное обнаружение движущихся точек в потоке LiDAR. | [original](https://github.com/hku-mars/M-detector) | [archive](https://github.com/ankelkoss/M-detector) | GPL-2.0 | 1 / 1 | 1 |

### Оптимизация карт

| Проект | Назначение и ценность | Оригинал | Форк | Лицензия | Ветки / теги | Releases |
|---|---|---|---|---|---:|---:|
| BALM | Эффективная bundle adjustment для согласования LiDAR-карт. | [original](https://github.com/hku-mars/BALM) | [archive](https://github.com/ankelkoss/BALM) | GPL-2.0 | 2 / 0 | 0 |
| Global-LVBA | Глобальная LiDAR‑visual bundle adjustment после FAST‑LIVO2. | [original](https://github.com/xuankuzcr/Global-LVBA) | [archive](https://github.com/ankelkoss/Global-LVBA) | MIT | 1 / 0 | 0 |
| HBA | Глобальная иерархическая оптимизация больших LiDAR-карт. | [original](https://github.com/hku-mars/HBA) | [archive](https://github.com/ankelkoss/HBA) | GPL-2.0 | 1 / 0 | 0 |
| LAMM | Слияние крупномасштабных многосессионных point-cloud карт и удаление динамики. | [original](https://github.com/hku-mars/LAMM) | [archive](https://github.com/ankelkoss/LAMM) | не указана | 1 / 0 | 0 |

### Прикладные системы

| Проект | Назначение и ценность | Оригинал | Форк | Лицензия | Ветки / теги | Releases |
|---|---|---|---|---|---:|---:|
| slope_inspection | LiDAR-инспекция склонов под плотной растительностью с БПЛА. | [original](https://github.com/hku-mars/slope_inspection) | [archive](https://github.com/ankelkoss/slope_inspection) | GPL-2.0 | 1 / 0 | 0 |

### Симуляция

| Проект | Назначение и ценность | Оригинал | Форк | Лицензия | Ветки / теги | Releases |
|---|---|---|---|---|---:|---:|
| MARSIM | Point-realistic LiDAR-симулятор с уникальными картами помещений, лесов и парковок. | [original](https://github.com/hku-mars/MARSIM) | [archive](https://github.com/ankelkoss/MARSIM) | GPL-2.0 | 4 / 2 | 2 |

### Уникальные зависимости

| Проект | Назначение и ценность | Оригинал | Форк | Лицензия | Ветки / теги | Releases |
|---|---|---|---|---|---:|---:|
| gsplat_cpp | C++-компоненты Gaussian Splatting для GS‑SDF. | [original](https://github.com/jianhengLiu/gsplat_cpp) | [archive](https://github.com/ankelkoss/gsplat_cpp) | не указана | 2 / 0 | 0 |
| kaolin_wisp_cpp | C++-адаптация компонентов Kaolin Wisp для GS‑SDF/M2Mapping. | [original](https://github.com/jianhengLiu/kaolin_wisp_cpp) | [archive](https://github.com/ankelkoss/kaolin_wisp_cpp) | не указана | 1 / 0 | 0 |
| llog | Лёгкая logging-библиотека автора нейронных mapping-проектов. | [original](https://github.com/jianhengLiu/llog) | [archive](https://github.com/ankelkoss/llog) | не указана | 1 / 0 | 0 |
| nerfacc_cpp | C++-компоненты NeRF acceleration для M2Mapping. | [original](https://github.com/jianhengLiu/nerfacc_cpp) | [archive](https://github.com/ankelkoss/nerfacc_cpp) | не указана | 1 / 0 | 0 |
| ply_utils | PLY-утилиты автора GS‑SDF/M2Mapping, закреплённые как submodule. | [original](https://github.com/jianhengLiu/ply_utils) | [archive](https://github.com/ankelkoss/ply_utils) | не указана | 1 / 0 | 0 |
| simple-knn | Специализированная KNN-реализация, закреплённая GS‑SDF. | [original](https://github.com/jianhengLiu/simple-knn) | [archive](https://github.com/ankelkoss/simple-knn) | NOASSERTION | 1 / 0 | 0 |
| tcnn_binding | C++ binding к tiny-cuda-nn, используемый нейронной реконструкцией. | [original](https://github.com/jianhengLiu/tcnn_binding) | [archive](https://github.com/ankelkoss/tcnn_binding) | не указана | 1 / 0 | 0 |

### Авторские модификации зависимостей

| Проект | Назначение и ценность | Оригинал | Форк | Лицензия | Ветки / теги | Releases |
|---|---|---|---|---|---:|---:|
| ceres-solver | Авторская Windows/Visual Studio 2017 версия Ceres с изменениями сборки и miniglog; сохраняется независимо от публичного upstream. | [original](https://github.com/ziv-lin/ceres-solver) | [archive](https://github.com/ankelkoss/ceres-solver) | NOASSERTION | 2 / 33 | 0 |
| kaolin | Авторская версия NVIDIA Kaolin, зафиксированная как подмодуль для 3D deep learning и нейронной реконструкции. | [original](https://github.com/jianhengLiu/kaolin) | [archive](https://github.com/ankelkoss/kaolin) | Apache-2.0 | 9 / 13 | 0 |
| gsplat | Авторская версия CUDA-растеризатора Gaussian Splatting, необходимая для точного воспроизведения зависимых проектов. | [original](https://github.com/jianhengLiu/gsplat) | [archive](https://github.com/ankelkoss/gsplat) | Apache-2.0 | 68 / 21 | 0 |
| nerfacc | Авторская версия ускорителя NeRF, используемая вложенной C++-обвязкой и экспериментальными пайплайнами. | [original](https://github.com/jianhengLiu/nerfacc) | [archive](https://github.com/ankelkoss/nerfacc) | NOASSERTION | 7 / 29 | 0 |

### Loop closure

| Проект | Назначение и ценность | Оригинал | Форк | Лицензия | Ветки / теги | Releases |
|---|---|---|---|---|---:|---:|
| btc_descriptor | Дескриптор BTC для распознавания мест по 3D-облакам точек. | [original](https://github.com/hku-mars/btc_descriptor) | [archive](https://github.com/ankelkoss/btc_descriptor) | не указана | 1 / 0 | 0 |
| iBTC | LiDAR-camera place recognition для сложных и вырожденных сцен, включая длинные коридоры. | [original](https://github.com/hku-mars/iBTC) | [archive](https://github.com/ankelkoss/iBTC) | GPL-2.0 | 1 / 0 | 0 |
| STD | 3D-дескриптор для place recognition и loop closure по облакам точек. | [original](https://github.com/hku-mars/STD) | [archive](https://github.com/ankelkoss/STD) | GPL-2.0 | 1 / 0 | 0 |

### SLAM и одометрия

| Проект | Назначение и ценность | Оригинал | Форк | Лицензия | Ветки / теги | Releases |
|---|---|---|---|---|---:|---:|
| DALIO | LIO с распознаванием геометрического вырождения (тоннели, коридоры). Кода в репозитории нет: выдаётся авторами по запросу. | [original](https://github.com/hku-mars/DALIO) | [archive](https://github.com/ankelkoss/DALIO) | не указана | 1 / 0 | 0 |
| decentralized_loam | Децентрализованные калибровка, локализация и картографирование несколькими LiDAR. | [original](https://github.com/hku-mars/decentralized_loam) | [archive](https://github.com/ankelkoss/decentralized_loam) | GPL-2.0 | 2 / 0 | 0 |
| FAST_LIO | Быстрая и устойчивая LiDAR-inertial odometry, базовая технология семейства HKU‑MARS. | [original](https://github.com/hku-mars/FAST_LIO) | [archive](https://github.com/ankelkoss/FAST_LIO) | GPL-2.0 | 2 / 0 | 0 |
| FAST-LIVO | Тесно связанная LiDAR–IMU–visual odometry с прямым использованием изображения. | [original](https://github.com/hku-mars/FAST-LIVO) | [archive](https://github.com/ankelkoss/FAST-LIVO) | GPL-2.0 | 1 / 0 | 0 |
| FAST-LIVO-RS | LIVO с учётом rolling-shutter искажений камеры. Кода в репозитории нет: выдаётся авторами по запросу. | [original](https://github.com/hku-mars/FAST-LIVO-RS) | [archive](https://github.com/ankelkoss/FAST-LIVO-RS) | не указана | 1 / 0 | 0 |
| FAST-LIVO2 | Быстрая LIVO для цветных облаков точек, mesh и нейронной реконструкции. | [original](https://github.com/hku-mars/FAST-LIVO2) | [archive](https://github.com/ankelkoss/FAST-LIVO2) | GPL-2.0 | 1 / 0 | 0 |
| loam_livox | LOAM, адаптированный для неравномерной развёртки Livox. | [original](https://github.com/hku-mars/loam_livox) | [archive](https://github.com/ankelkoss/loam_livox) | GPL-2.0 | 1 / 1 | 1 |
| LTAOM | Долговременная ассоциация, loop closure и многосессионное LIO-картографирование. | [original](https://github.com/hku-mars/LTAOM) | [archive](https://github.com/ankelkoss/LTAOM) | Apache-2.0 | 1 / 0 | 0 |
| Point-LIO | Высокочастотная LiDAR-inertial odometry для агрессивного движения. | [original](https://github.com/hku-mars/Point-LIO) | [archive](https://github.com/ankelkoss/Point-LIO) | NOASSERTION | 2 / 0 | 0 |
| r2live | Предшественник R3LIVE: тесно связанная LiDAR–IMU–visual оценка состояния и карта. | [original](https://github.com/hku-mars/r2live) | [archive](https://github.com/ankelkoss/r2live) | GPL-2.0 | 1 / 0 | 0 |
| r3live | Цветное LiDAR–IMU–visual картографирование, point cloud и mesh реконструкция. | [original](https://github.com/hku-mars/r3live) | [archive](https://github.com/ankelkoss/r3live) | GPL-2.0 | 1 / 1 | 1 |
| Swarm-LIO2 | Децентрализованная LIO для групп LiDAR-БПЛА. | [original](https://github.com/hku-mars/Swarm-LIO2) | [archive](https://github.com/ankelkoss/Swarm-LIO2) | GPL-2.0 | 1 / 0 | 0 |
| UMI-3D | Полный SLAM и data-processing pipeline портативной UMI‑3D системы. | [original](https://github.com/hku-mars/UMI-3D) | [archive](https://github.com/ankelkoss/UMI-3D) | GPL-2.0 | 1 / 1 | 2 |
| Voxel-SLAM | Voxel-based SLAM с loop closure и online relocalization. | [original](https://github.com/hku-mars/Voxel-SLAM) | [archive](https://github.com/ankelkoss/Voxel-SLAM) | GPL-2.0 | 1 / 0 | 0 |

## Уникальные зависимости

- В `FAST_LIO` submodule `ikd-Tree` архивируется отдельным форком, включая ветку `fast_lio`.
- Для `GS-SDF` и `M2Mapping` отдельно сохраняются авторские `ply_utils`, `llog`, `kaolin_wisp_cpp`, `tcnn_binding`, `gsplat_cpp`, `simple-knn` и `nerfacc_cpp`.
- Вложенные авторские версии `kaolin`, `gsplat` и `nerfacc` также сохраняются отдельными форками; их общедоступные submodules (`CUB`, `GLM`, `pycolmap`, benchmark-зависимости) и submodules PX4 сохранены дополнительными форками (см. «Дополнение 2026-12-05»).
- В форке `ROG-Map` дополнительно сохраняется ветка `neural_mapping` из форка автора `jianhengLiu/ROG-Map`.
- Для `PULSAR` отдельно сохраняется `lawrence-cn/PULSAR_PX4`.

## Дополнительные материалы

Материалы из внешних ссылок без подтверждённых условий публичного перераспространения собираются в отдельном [приватном репозитории `3d-scanning-external-materials-private`](https://github.com/ankelkoss/3d-scanning-external-materials-private). Доступ к нему имеет только владелец и явно добавленные участники; публичный каталог хранит ссылки, статусы и общие итоги.

### Сохраняются

- `MARSIM`: [high_res_maps](https://github.com/ankelkoss/MARSIM/releases/tag/high_res_maps) и [low_res_maps](https://github.com/ankelkoss/MARSIM/releases/tag/low_res_maps) — 20 point-cloud карт, 9 143 916 443 байта; размеры и 20 SHA‑256 проверены.
- `M-detector`: [FAST_LIO.zip](https://github.com/ankelkoss/M-detector/releases/tag/FAST_LIO) — 238 366 байт, SHA‑256 проверен.
- `LiDAR_IMU_Init`: [ceres-solver-2.0.0.zip](https://github.com/ankelkoss/LiDAR_IMU_Init/releases/download/v1.0/ceres-solver-2.0.0.zip) — авторский repack Ceres 2.0.0, 12 069 643 байта; 678 официальных файлов совпадают, добавлены 116 generated docs/VERSION, SHA‑256 проверен.
- `R3LIVE-dataset`: [архивный Release](https://github.com/ankelkoss/r3live_dataset/releases/tag/r3live-dataset-archive-2026-12-02) — 14 ROS Bag, 55 858 610 427 байт, лицензия CC BY-NC-SA 4.0; крупные файлы разделены, все части, размеры, digests и инструкции восстановления проверены.
- `Mesh-Learner`: [архивный Release](https://github.com/ankelkoss/Mesh-Learner/releases/tag/licensed-dataset-2026-12-03) — авторский датасет 3 766 701 013 байт под CC BY-NC 4.0; исходный ZIP разделён на 2 части, SHA‑256 исходника и частей проверены.
- `UMI-3D`: [архивный Release](https://github.com/ankelkoss/UMI-3D/releases/tag/licensed-datasets-2026-12-03) — три project-specific датасета Cup, Curtain и Door + Cup общим объёмом 8 320 939 134 байта под MIT; опубликованы 6 частей, лицензии и манифесты с SHA‑256.
- `IPC`: [fmt.zip](https://github.com/ankelkoss/IPC/releases/tag/v0.1) — копия архива fmt из Release оригинала, 904 392 байта, MIT, SHA‑256 проверен.
- Метаданные оригинальных Releases для `loam_livox`, `r3live`, `UMI-3D` и `UMI-3D-Hardware`.

### Не дублируются

- Неизменённые upstream-библиотеки и стандартные пакеты не дублируются; их авторские модификации и project-specific repack архивируются.
- KITTI, NCLT, Hilti, Replica и другие независимо доступные публичные датасеты.
- Научные статьи, arXiv, ROS, CUDA, PCL, OpenCV, Eigen, Ceres и стандартные драйверы.

### Приватный архив внешних ссылок

Внешние ROS Bag, point-cloud, calibration и demo-файлы без явной лицензии на публичное повторное распространение переносятся в приватный репозиторий [`3d-scanning-external-materials-private`](https://github.com/ankelkoss/3d-scanning-external-materials-private). Для полученных файлов публикуются размеры, SHA‑256 и манифесты; недоступные, удалённые или требующие авторизации ресурсы сохраняются как URL и диагностические метаданные с явным статусом.

<!-- extra:start -->
## Дополнение 2026-12-05

Повторный аудит показал, что для 3D-проекта нужны ещё зависимости и работы авторов, которых не было среди первых 69 форков. Добавлено форков: 43 (все ветки и теги; связь parent/source, refs и SHA проверены: пропусков 0, расхождений 0). Они перечислены в `additional_repositories` файла [archive-index.json](archive-index.json).

### Драйверы Livox

| Проект | Назначение | Оригинал | Форк | Лицензия | Ветки / теги |
|---|---|---|---|---|---:|
| livox_ros_driver | ROS-драйвер LiDAR Livox (v1): зависимость 19 проектов архива (FAST-LIO, FAST-LIVO, R3LIVE, loam_livox и др.). | [original](https://github.com/Livox-SDK/livox_ros_driver) | [archive](https://github.com/ankelkoss/livox_ros_driver) | NOASSERTION | 1 / 3 |
| Livox-SDK | Livox SDK: C/C++ API для получения данных LiDAR Livox (MID/Horizon/Avia). | [original](https://github.com/Livox-SDK/Livox-SDK) | [archive](https://github.com/ankelkoss/Livox-SDK) | NOASSERTION | 3 / 10 |
| livox_ros_driver2 | ROS/ROS2-драйвер Livox для Mid-360, HAP и новых серий; нужен FAST-LIO2/FAST-LIVO2 на новых сенсорах. | [original](https://github.com/Livox-SDK/livox_ros_driver2) | [archive](https://github.com/ankelkoss/livox_ros_driver2) | NOASSERTION | 1 / 9 |
| Livox-SDK2 | Livox SDK2: низкоуровневый SDK для Mid-360, HAP и новых LiDAR. | [original](https://github.com/Livox-SDK/Livox-SDK2) | [archive](https://github.com/ankelkoss/Livox-SDK2) | NOASSERTION | 1 / 7 |
| livox_mapping | Livox Mapping: LOAM-подобная система картографирования на Livox от производителя. | [original](https://github.com/Livox-SDK/livox_mapping) | [archive](https://github.com/ankelkoss/livox_mapping) | NOASSERTION | 1 / 0 |

### Работы авторов FAST-LIVO2

| Проект | Назначение | Оригинал | Форк | Лицензия | Ветки / теги |
|---|---|---|---|---|---:|
| FAST-LIVO2-RTK | FAST-LIVO2 с RTK: привязка LiDAR-inertial-visual одометрии к глобальной системе координат. | [original](https://github.com/xuankuzcr/FAST-LIVO2-RTK) | [archive](https://github.com/ankelkoss/FAST-LIVO2-RTK) | GPL-2.0 | 1 / 0 |
| FAST-Calib2 | Вторая версия FAST-Calib: калибровка LiDAR–камера и инструментов сбора данных. | [original](https://github.com/xuankuzcr/FAST-Calib2) | [archive](https://github.com/ankelkoss/FAST-Calib2) | GPL-2.0 | 1 / 0 |
| Handheld_ws | Рабочее пространство ROS ручного LIV-сканера (драйверы и конфигурации). | [original](https://github.com/xuankuzcr/Handheld_ws) | [archive](https://github.com/ankelkoss/Handheld_ws) | не указана | 1 / 0 |
| our_sensor_suit | Конструкция и описание сенсорного комплекта авторов FAST-LIVO. | [original](https://github.com/xuankuzcr/our_sensor_suit) | [archive](https://github.com/ankelkoss/our_sensor_suit) | не указана | 1 / 0 |

### Зависимости SLAM

| Проект | Назначение | Оригинал | Форк | Лицензия | Ветки / теги |
|---|---|---|---|---|---:|
| rpg_vikit | Библиотека Vikit (камеры, математика, утилиты), форк авторов FAST-LIVO/FAST-LIVO2, используемый ими как зависимость. | [original](https://github.com/xuankuzcr/rpg_vikit) | [archive](https://github.com/ankelkoss/rpg_vikit) | не указана | 2 / 0 |
| rpg_vikit_uzh-rpg | Оригинальный uzh-rpg/rpg_vikit (Vikit: камеры, математика, утилиты); сохранён под именем rpg_vikit_uzh-rpg, чтобы не совпадать с форком авторов FAST-LIVO. | [original](https://github.com/uzh-rpg/rpg_vikit) | [archive](https://github.com/ankelkoss/rpg_vikit_uzh-rpg) | не указана | 1 / 0 |
| rpg_svo_pro_open | SVO Pro: полупрямая визуальная одометрия (open-source версия); её идеи использованы в FAST-LIVO. | [original](https://github.com/uzh-rpg/rpg_svo_pro_open) | [archive](https://github.com/ankelkoss/rpg_svo_pro_open) | GPL-3.0 | 1 / 0 |
| LINS---LiDAR-inertial-SLAM | LINS: LiDAR-inertial SLAM на iterated ESKF; используется как пример в IKFoM. | [original](https://github.com/ChaoqinRobotics/LINS---LiDAR-inertial-SLAM) | [archive](https://github.com/ankelkoss/LINS---LiDAR-inertial-SLAM) | не указана | 1 / 0 |

### Зависимости 3D-реконструкции

| Проект | Назначение | Оригинал | Форк | Лицензия | Ветки / теги |
|---|---|---|---|---|---:|
| tiny-cuda-nn | Быстрые нейросети и hash-encoding на CUDA; submodule tcnn_binding в GS-SDF и M2Mapping. | [original](https://github.com/NVlabs/tiny-cuda-nn) | [archive](https://github.com/ankelkoss/tiny-cuda-nn) | NOASSERTION | 14 / 7 |
| kaolin-wisp | NVIDIA Kaolin-Wisp: библиотека нейронных полей; основа kaolin_wisp_cpp в M2Mapping. | [original](https://github.com/NVIDIAGameWorks/kaolin-wisp) | [archive](https://github.com/ankelkoss/kaolin-wisp) | NOASSERTION | 3 / 3 |
| CuMCubes | CUDA-реализация Marching Cubes для извлечения сеток из SDF/нейронных полей. | [original](https://github.com/lzhnb/CuMCubes) | [archive](https://github.com/ankelkoss/CuMCubes) | BSD-3-Clause | 1 / 0 |

### Прикладные системы

| Проект | Назначение | Оригинал | Форк | Лицензия | Ветки / теги |
|---|---|---|---|---|---:|
| UMI-3D-Policy | Код обучения и запуска политик UMI-3D (манипуляция по данным портативного 3D-сенсора). | [original](https://github.com/Physical-Intelligence-Laboratory/UMI-3D-Policy) | [archive](https://github.com/ankelkoss/UMI-3D-Policy) | Apache-2.0 | 1 / 0 |

### Картографирование

| Проект | Назначение | Оригинал | Форк | Лицензия | Ветки / теги |
|---|---|---|---|---|---:|
| FAST_LIO_LOCALIZATION | Локализация на готовой карте поверх FAST-LIO (скан-матчинг по заранее построенной PCD-карте). | [original](https://github.com/HViktorTsoi/FAST_LIO_LOCALIZATION) | [archive](https://github.com/ankelkoss/FAST_LIO_LOCALIZATION) | GPL-2.0 | 1 / 0 |

### Калибровка

| Проект | Назначение | Оригинал | Форк | Лицензия | Ветки / теги |
|---|---|---|---|---|---:|
| velo2cam_calibration | velo2cam_calibration: автоматическая калибровка LiDAR–камера и LiDAR–LiDAR по мишени. | [original](https://github.com/beltransen/velo2cam_calibration) | [archive](https://github.com/ankelkoss/velo2cam_calibration) | GPL-2.0 | 1 / 2 |

### Инструменты

| Проект | Назначение | Оригинал | Форк | Лицензия | Ветки / теги |
|---|---|---|---|---|---:|
| rviz_map_plugin | RViz-плагин отображения карт и сеток; зависимость авторских мэпперов M2Mapping. | [original](https://github.com/jianhengLiu/rviz_map_plugin) | [archive](https://github.com/ankelkoss/rviz_map_plugin) | не указана | 1 / 0 |
| rviz_fps_plugin | RViz-плагин камеры от первого лица для осмотра 3D-карт. | [original](https://github.com/jianhengLiu/rviz_fps_plugin) | [archive](https://github.com/ankelkoss/rviz_fps_plugin) | не указана | 4 / 0 |
| viral_eval | Скрипты оценки траекторий датасета VIRAL (NTU); используется в проектах LiDAR-визуальной одометрии. | [original](https://github.com/ntu-aris/viral_eval) | [archive](https://github.com/ankelkoss/viral_eval) | не указана | 1 / 0 |

### Submodules

| Проект | Назначение | Оригинал | Форк | Лицензия | Ветки / теги |
|---|---|---|---|---|---:|
| SiftGPU | SiftGPU: SIFT на GPU; submodule Global-LVBA (upstream в архиве у автора). | [original](https://github.com/pitzer/SiftGPU) | [archive](https://github.com/ankelkoss/SiftGPU) | NOASSERTION (архив upstream) | 1 / 0 |
| glm | GLM: математическая библиотека для графики; submodule gsplat. | [original](https://github.com/g-truc/glm) | [archive](https://github.com/ankelkoss/glm) | NOASSERTION | 17 / 69 |
| cub | NVIDIA CUB: примитивы CUDA; submodule kaolin (upstream в архиве у NVIDIA). | [original](https://github.com/NVIDIA/cub) | [archive](https://github.com/ankelkoss/cub) | BSD-3-Clause (архив upstream) | 15 / 85 |
| pycolmap | pycolmap (rmbrualla): чтение COLMAP-проектов; submodule nerfacc. | [original](https://github.com/rmbrualla/pycolmap) | [archive](https://github.com/ankelkoss/pycolmap) | MIT | 1 / 0 |
| tensorf | TensoRF для бенчмарков nerfacc; submodule nerfacc. | [original](https://github.com/liruilong940607/tensorf) | [archive](https://github.com/ankelkoss/tensorf) | MIT | 2 / 0 |
| barf | BARF для бенчмарков nerfacc; submodule nerfacc. | [original](https://github.com/liruilong940607/barf) | [archive](https://github.com/ankelkoss/barf) | MIT | 2 / 0 |
| tineuvox | TiNeuVox для бенчмарков nerfacc; submodule nerfacc. | [original](https://github.com/liruilong940607/tineuvox) | [archive](https://github.com/ankelkoss/tineuvox) | Apache-2.0 | 2 / 0 |
| kplanes | K-Planes для бенчмарков nerfacc; submodule nerfacc. | [original](https://github.com/liruilong940607/kplanes) | [archive](https://github.com/ankelkoss/kplanes) | NOASSERTION | 2 / 0 |

### Submodules PX4

| Проект | Назначение | Оригинал | Форк | Лицензия | Ветки / теги |
|---|---|---|---|---|---:|
| c_library_v2 | MAVLink C library v2: протокол связи автопилота; submodule PULSAR_PX4. | [original](https://github.com/mavlink/c_library_v2) | [archive](https://github.com/ankelkoss/c_library_v2) | не указана | 3 / 0 |
| uavcan | libuavcan: UAVCAN для PX4; submodule PULSAR_PX4. | [original](https://github.com/PX4/uavcan) | [archive](https://github.com/ankelkoss/uavcan) | MIT | 5 / 0 |
| jMAVSim | jMAVSim: симулятор мультикоптера PX4; submodule PULSAR_PX4. | [original](https://github.com/PX4/jMAVSim) | [archive](https://github.com/ankelkoss/jMAVSim) | BSD-3-Clause | 7 / 0 |
| sitl_gazebo | sitl_gazebo: плагины Gazebo для PX4 SITL; submodule PULSAR_PX4. | [original](https://github.com/PX4/sitl_gazebo) | [archive](https://github.com/ankelkoss/sitl_gazebo) | не указана | 51 / 0 |
| Matrix | PX4 Matrix: шаблонная библиотека линейной алгебры (архивирована upstream); submodule PULSAR_PX4. | [original](https://github.com/PX4/Matrix) | [archive](https://github.com/ankelkoss/Matrix) | BSD-3-Clause (архив upstream) | 14 / 3 |
| ecl | PX4 ECL: библиотека оценки состояния EKF (архивирована upstream); submodule PULSAR_PX4. | [original](https://github.com/PX4/ecl) | [archive](https://github.com/ankelkoss/ecl) | BSD-3-Clause (архив upstream) | 54 / 4 |
| cmake_hexagon | cmake_hexagon: сборка под Qualcomm Hexagon; submodule PULSAR_PX4. | [original](https://github.com/PX4/cmake_hexagon) | [archive](https://github.com/ankelkoss/cmake_hexagon) | не указана | 16 / 0 |
| GpsDrivers | GpsDrivers: драйверы GPS PX4; submodule PULSAR_PX4. | [original](https://github.com/PX4/GpsDrivers) | [archive](https://github.com/ankelkoss/GpsDrivers) | BSD-3-Clause | 36 / 0 |
| micro-CDR | Micro-CDR: сериализация микро-XRCE; submodule PULSAR_PX4. | [original](https://github.com/PX4/micro-CDR) | [archive](https://github.com/ankelkoss/micro-CDR) | Apache-2.0 | 3 / 4 |
| NuttX | NuttX (форк PX4): RTOS прошивки PX4; submodule PULSAR_PX4. | [original](https://github.com/PX4/NuttX) | [archive](https://github.com/ankelkoss/NuttX) | Apache-2.0 | 136 / 149 |
| NuttX-apps | NuttX-apps (форк PX4): приложения NuttX; submodule PULSAR_PX4. | [original](https://github.com/PX4/NuttX-apps) | [archive](https://github.com/ankelkoss/NuttX-apps) | Apache-2.0 | 45 / 79 |
| dspal | dspal: слой абстракции DSP Qualcomm Snapdragon; submodule PULSAR_PX4. | [original](https://github.com/ATLFlight/dspal) | [archive](https://github.com/ankelkoss/dspal) | NOASSERTION | 10 / 1 |
| PX4-FlightGear-Bridge | PX4-FlightGear-Bridge: мост симулятора FlightGear; submodule PULSAR_PX4. | [original](https://github.com/PX4/PX4-FlightGear-Bridge) | [archive](https://github.com/ankelkoss/PX4-FlightGear-Bridge) | BSD-3-Clause | 1 / 0 |

### Issues и Pull Requests

Снимок Issues, PR и комментариев всех 69 источников: 2703 issues, 167 PR, 8106 комментариев, 15 комментариев к коду. Файлы и счётчики — в [upstream-issues](upstream-issues/README.md).

### Docker-образы

- `kenny0407/marslab_fastlio2:latest` (образ из README FAST_LIO) — сохранён в приватном архиве как OCI-образ (linux/amd64), 1 548 840 960 байт; SHA‑256 и digest манифеста образа в [integrity-report.json](integrity-report.json).
- `alexwanwan/mesh_learner:latest` (образ из README Mesh-Learner) — 13,6 ГБ в сжатом виде, не копировался; метаданные Docker Hub сохранены в приватном реестре.

### Новые внешние ссылки

Найдено 29 ссылок на датасеты и образы во вложенной документации, которых не было в реестре; решения по ним — в разделе «Дополнительно найденные ссылки» файла [external-materials.md](external-materials.md). Из них получены и сохранены в приватном архиве `lidar_imu_dataset.zip` (IKFoM), `calibration.yaml` и `Bright_Screen_Wall.bag` (Global-LVBA / FAST-LIVO2-Dataset). Остальные 19 файлов папки FAST-LIVO2-Dataset Google Drive не отдаёт (Quota exceeded): для них нужна ручная копия «Создать копию» в Drive.
<!-- extra:end -->

## Дополнение 2026-12-08

Добавлено 22 форка: библиотеки, которые инструкции авторов предлагают скачать из чужих репозиториев, и недостающие вложенные submodules. Ветки (324) и теги (326) сверены: пропусков 0, расхождений 0. В `klt_feature_tracker` дополнительно создана ветка `pr-cmake` из копии PX4: без неё нужный commit не был закреплён в форке. 9 декабря так же закреплены commit-ы прошивки PULSAR (ветки `pulsar-pinned` в `Matrix`, `ecl`, `c_library_v2`) и сохранён `fmt.zip` в Release форка `IPC`.

### Внешние зависимости сборки

| Проект | Назначение | Оригинал | Форк | Лицензия | Ветки / теги |
|---|---|---|---|---|---:|
| Sophus | Группы Ли для C++. FAST-LIVO, FAST-LIVO2 и FAST-LIVO2-RTK требуют старый commit a621ff. | [original](https://github.com/strasdat/Sophus) | [archive](https://github.com/ankelkoss/Sophus) | NOASSERTION | 14 / 7 |
| Sophus_bitcat-tech | Версия Sophus, которую просит инструкция UMI-3D. | [original](https://github.com/bitcat-tech/Sophus) | [archive](https://github.com/ankelkoss/Sophus_bitcat-tech) | не указана | 1 / 0 |
| gnss_comm | Определения и функции для сырых измерений GNSS; нужен FAST-LIVO2-RTK. | [original](https://github.com/HKUST-Aerial-Robotics/gnss_comm) | [archive](https://github.com/ankelkoss/gnss_comm) | GPL-3.0 | 1 / 0 |
| gtsam | Библиотека факторных графов; нужна HBA, LAMM, STD, Voxel-SLAM, FAST-LIVO2-RTK и другим. | [original](https://github.com/borglab/gtsam) | [archive](https://github.com/ankelkoss/gtsam) | NOASSERTION | 136 / 54 |
| IPC | Планирование и управление квадрокоптером HKU-MaRS; нужен slope_inspection. | [original](https://github.com/hku-mars/IPC) | [archive](https://github.com/ankelkoss/IPC) | не указана | 1 / 1 |
| osqp | Решатель квадратичных задач; IPC просит версию ниже 0.6.3. | [original](https://github.com/osqp/osqp) | [archive](https://github.com/ankelkoss/osqp) | Apache-2.0 | 52 / 19 |
| osqp-eigen | Обёртка OSQP для Eigen; нужна IPC и slope_inspection. | [original](https://github.com/robotology/osqp-eigen) | [archive](https://github.com/ankelkoss/osqp-eigen) | BSD-3-Clause | 9 / 18 |
| geometry2 | tf2 с ветками BadgerTechnologies; Point-LIO предлагает его против потока сообщений в логе. | [original](https://github.com/BadgerTechnologies/geometry2) | [archive](https://github.com/ankelkoss/geometry2) | не указана | 17 / 57 |

### Вложенные submodules зависимостей

| Проект | Назначение | Оригинал | Форк | Лицензия | Ветки / теги |
|---|---|---|---|---|---:|
| qdldl | LDL-разложение; submodule osqp версий 0.6.x, slope_inspection просит версию ниже 0.1.7. | [original](https://github.com/osqp/qdldl) | [archive](https://github.com/ankelkoss/qdldl) | Apache-2.0 | 18 / 10 |
| cutlass | Матричные операции CUDA; submodule tiny-cuda-nn. | [original](https://github.com/NVIDIA/cutlass) | [archive](https://github.com/ankelkoss/cutlass) | NOASSERTION | 33 / 70 |
| fmt | Форматирование строк C++; submodule tiny-cuda-nn. | [original](https://github.com/fmtlib/fmt) | [archive](https://github.com/ankelkoss/fmt) | MIT | 7 / 59 |
| cmrc | Встраивание ресурсов в CMake; submodule tiny-cuda-nn. | [original](https://github.com/vector-of-bool/cmrc) | [archive](https://github.com/ankelkoss/cmrc) | MIT | 1 / 2 |
| pytorch-ssim | Метрика SSIM для PyTorch; submodule barf. | [original](https://github.com/Po-Hsun-Su/pytorch-ssim) | [archive](https://github.com/ankelkoss/pytorch-ssim) | NOASSERTION | 1 / 1 |
| DSDL | Описания сообщений DroneCAN; submodule uavcan. | [original](https://github.com/dronecan/DSDL) | [archive](https://github.com/ankelkoss/DSDL) | MIT | 8 / 0 |
| pydronecan | DroneCAN на Python; submodule uavcan. | [original](https://github.com/dronecan/pydronecan) | [archive](https://github.com/ankelkoss/pydronecan) | MIT | 2 / 28 |
| jMAVlib | Java-библиотека MAVLink; submodule jMAVSim. | [original](https://github.com/PX4/jMAVlib) | [archive](https://github.com/ankelkoss/jMAVlib) | не указана | 4 / 0 |
| OpticalFlow | Расчёт оптического потока PX4; submodule sitl_gazebo. | [original](https://github.com/PX4/OpticalFlow) | [archive](https://github.com/ankelkoss/OpticalFlow) | BSD-3-Clause | 9 / 0 |
| klt_feature_tracker | Отслеживание особых точек; submodule OpticalFlow. | [original](https://github.com/ethz-ait/klt_feature_tracker) | [archive](https://github.com/ankelkoss/klt_feature_tracker) | BSD-3-Clause | 1 / 0 |
| FlightGear-Rascal | Модель самолёта для FlightGear; submodule PX4-FlightGear-Bridge. | [original](https://github.com/ThunderFly-aerospace/FlightGear-Rascal) | [archive](https://github.com/ankelkoss/FlightGear-Rascal) | GPL-3.0 | 2 / 0 |
| FlightGear-TF-G1 | Модель автожира TF-G1; submodule PX4-FlightGear-Bridge. | [original](https://github.com/ThunderFly-aerospace/FlightGear-TF-G1) | [archive](https://github.com/ankelkoss/FlightGear-TF-G1) | GPL-3.0 | 3 / 0 |
| FlightGear-TF-R1 | Модель аппарата TF-R1; submodule PX4-FlightGear-Bridge. | [original](https://github.com/ThunderFly-aerospace/FlightGear-TF-R1) | [archive](https://github.com/ankelkoss/FlightGear-TF-R1) | GPL-3.0 | 2 / 0 |
| FlightGear-TF-G2 | Модель автожира TF-G2; submodule PX4-FlightGear-Bridge. | [original](https://github.com/ThunderFly-aerospace/FlightGear-TF-G2) | [archive](https://github.com/ankelkoss/FlightGear-TF-G2) | GPL-3.0 | 2 / 0 |

## Проверка целостности

Для каждого форка проверяются:

1. Связь `parent/source` с оригиналом.
2. Полный набор веток и тегов и их commit SHA.
3. Наличие submodule refs и закреплённых коммитов.
4. Releases, имена assets, размеры и SHA‑256.
5. Отсутствие Git LFS pointers без доступных объектов.
6. Отсутствие изменений в оригинальных ветках пользователя.

## Ограничения

- Fork GitHub не переносит Issues, Pull Requests и Releases автоматически: Issues и PR всех 69 источников сохранены снимком в [upstream-issues](upstream-issues/README.md); значимые ссылки и отдельно разрешённые assets фиксируются здесь.
- Пустые GitHub Wiki не копируются.
- Материалы без лицензии не переопубликовываются.
- Архив не гарантирует работоспособность проектов на современном окружении: проекты намеренно не устанавливались и не компилировались.

