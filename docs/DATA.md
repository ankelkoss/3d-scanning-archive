# Файлы данных в Releases форков

Это файлы, которых нет в Git-истории. Полный список с SHA-256: [public-assets.json](public-assets.json).
Как скачать и проверить: [раздел «Восстановление»](../ARCHIVE-GUIDE.md#8-как-восстановить).

Приватные файлы здесь не перечислены: их опись лежит в приватном репозитории, `docs/FILES.md`.

## IPC

- **Что это:** Архив библиотеки fmt (commit 3a951a66cb с одной добавленной строкой в CMakeLists.txt).
- **Зачем:** README проекта IPC просит ставить fmt именно из него.
- **Откуда взято:** Release оригинала hku-mars/IPC.
- **Условия:** MIT (fmt).

- **Releases:** [v0.1](https://github.com/ankelkoss/IPC/releases/tag/v0.1)

| Файл | Размер | Частей |
|---|---:|---:|
| `fmt.zip` | 904,4 КБ | 1 |

## LiDAR_IMU_Init

- **Что это:** Перепакованный авторами Ceres 2.0.0.
- **Зачем:** Зависимость сборки LiDAR_IMU_Init.
- **Откуда взято:** Release оригинала hku-mars/LiDAR_IMU_Init.
- **Условия:** лицензия Ceres.

- **Releases:** [v1.0](https://github.com/ankelkoss/LiDAR_IMU_Init/releases/tag/v1.0)

| Файл | Размер | Частей |
|---|---:|---:|
| `ceres-solver-2.0.0.zip` | 12,1 МБ | 1 |

## M-detector

- **Что это:** Изменённая версия FAST-LIO, которую использует M-detector.
- **Зачем:** Без неё M-detector не запускается по инструкции.
- **Откуда взято:** Release оригинала hku-mars/M-detector.
- **Условия:** GPL-2.0.

- **Releases:** [FAST_LIO](https://github.com/ankelkoss/M-detector/releases/tag/FAST_LIO)

| Файл | Размер | Частей |
|---|---:|---:|
| `FAST_LIO.zip` | 238,4 КБ | 1 |

## MARSIM

- **Что это:** Карты-облака точек для симулятора MARSIM.
- **Зачем:** Проверять навигацию и алгоритмы без реального сканера.
- **Откуда взято:** копия Release оригинала hku-mars/MARSIM.
- **Условия:** как у проекта (GPL-2.0).

- **Releases:** [high_res_maps](https://github.com/ankelkoss/MARSIM/releases/tag/high_res_maps), [low_res_maps](https://github.com/ankelkoss/MARSIM/releases/tag/low_res_maps)

| Файл | Размер | Частей |
|---|---:|---:|
| `common_forest_005.pcd` | 1,0 ГБ | 1 |
| `complex_forest_005.pcd` | 449,4 МБ | 1 |
| `complex_parking_garage_001.pcd` | 1,5 ГБ | 1 |
| `historical_building_001.pcd` | 2,1 ГБ | 1 |
| `indoor1_001.pcd` | 636,9 МБ | 1 |
| `indoor2_001.pcd` | 728,1 МБ | 1 |
| `indoor3_001.pcd` | 736,9 МБ | 1 |
| `large_office_001.pcd` | 1,2 ГБ | 1 |
| `simple_parking_garage_001.pcd` | 585,0 МБ | 1 |
| `small_forest_002.pcd` | 36,5 МБ | 1 |
| `common_forest_01.pcd` | 46,4 МБ | 1 |
| `complex_forest_01.pcd` | 61,1 МБ | 1 |
| `complex_parking_garage_01.pcd` | 16,7 МБ | 1 |
| `historical_building_01.pcd` | 13,1 МБ | 1 |
| `indoor1_01.pcd` | 4,3 МБ | 1 |
| `indoor2_01.pcd` | 5,2 МБ | 1 |
| `indoor3_01.pcd` | 5,6 МБ | 1 |
| `large_office_01.pcd` | 7,0 МБ | 1 |
| `simple_parking_garage_01.pcd` | 3,7 МБ | 1 |
| `small_forest_01.pcd` | 5,1 МБ | 1 |

## Mesh-Learner

- **Что это:** Авторский датасет Mesh-Learner.
- **Зачем:** Воспроизводить текстурирование mesh.
- **Откуда взято:** ссылка из README Mesh-Learner (см. *.manifest.json).
- **Условия:** CC BY-NC 4.0: только некоммерческое использование.

- **Releases:** [licensed-dataset-2026-12-03](https://github.com/ankelkoss/Mesh-Learner/releases/tag/licensed-dataset-2026-12-03)

| Файл | Размер | Частей |
|---|---:|---:|
| `mesh_learner_dataset.zip` | 3,8 ГБ | 2 |

## r3live_dataset

- **Что это:** 14 записей ROS Bag R3LIVE (LiDAR + камера + IMU).
- **Зачем:** Проверять цветное картографирование и вырожденные сцены.
- **Откуда взято:** OneDrive автора (ссылка в файлах *.metadata.txt).
- **Условия:** CC BY-NC-SA 4.0: только некоммерческое использование.

- **Releases:** [r3live-dataset-archive-2026-12-02](https://github.com/ankelkoss/r3live_dataset/releases/tag/r3live-dataset-archive-2026-12-02)

| Файл | Размер | Частей |
|---|---:|---:|
| `degenerate_seq_00.bag` | 2,1 ГБ | 3 |
| `degenerate_seq_01.bag` | 2,1 ГБ | 2 |
| `degenerate_seq_02.bag` | 864,8 МБ | 1 |
| `hku_campus_seq_00.bag` | 1,4 ГБ | 1 |
| `hku_campus_seq_01.bag` | 2,2 ГБ | 3 |
| `hku_campus_seq_02.bag` | 2,3 ГБ | 3 |
| `hku_campus_seq_03.bag` | 1,3 ГБ | 1 |
| `hku_main_building.bag` | 8,4 ГБ | 9 |
| `hku_park_00.bag` | 1,8 ГБ | 1 |
| `hku_park_01.bag` | 2,7 ГБ | 3 |
| `hkust_campus_00.bag` | 7,5 ГБ | 8 |
| `hkust_campus_01.bag` | 8,2 ГБ | 8 |
| `hkust_campus_02.bag` | 3,5 ГБ | 4 |
| `hkust_campus_03.bag` | 11,5 ГБ | 11 |

## UMI-3D

- **Что это:** Три датасета UMI-3D: Cup, Curtain, Door + Cup.
- **Зачем:** Обучать политики манипулятора по данным портативного сенсора.
- **Откуда взято:** Hugging Face ZIMBOT (см. *.manifest.json).
- **Условия:** MIT.

- **Releases:** [licensed-datasets-2026-12-03](https://github.com/ankelkoss/UMI-3D/releases/tag/licensed-datasets-2026-12-03)

| Файл | Размер | Частей |
|---|---:|---:|
| `dataset_cup_umi_3d.zarr.zip` | 5,9 ГБ | 4 |
| `dataset_curtain_umi_3d.zarr.zip` | 1,1 ГБ | 1 |
| `dataset_door_cup.zarr.zip` | 1,3 ГБ | 1 |
