# Руководство по архиву: что здесь, откуда взято и зачем

Написано для владельца архива, который открывает его через месяцы или годы и разбирается сам, без помощников. Состояние на 9 декабря 2026 года.

Дополнения к руководству:

- [docs/PROJECTS.md](docs/PROJECTS.md): все 134 репозитория, что каждый даёт и что ему нужно;
- [docs/DATA.md](docs/DATA.md): файлы данных в публичных Releases;
- [docs/DEPENDENCIES.md](docs/DEPENDENCIES.md): submodules и откуда их брать;
- [tools/](tools/): скрипты восстановления и проверки;
- [README.md](README.md): каталог с лицензиями, ветками и тегами.

## 1. Зачем всё это

Цель — собрать портативный 3D-сканер для зданий, промышленных объектов, тоннелей и бункеров. Большая часть нужного кода, чертежей и тестовых записей принадлежит лаборатории HKU-MaRS (Университет Гонконга) и связанным авторам. Ссылки на такие материалы со временем умирают: удаляют файлы в Google Drive, закрывают репозитории. Архив нужен, чтобы всё это осталось под вашим контролем.

Архив хранит материалы. Ни один проект не устанавливался и не компилировался, поэтому работоспособность не гарантирована.

## 2. Где что лежит

| Место | Что там | Объём | Что случится, если пропадёт |
|---|---|---|---|
| 134 форка в [github.com/ankelkoss](https://github.com/ankelkoss?tab=repositories) | Код, история, чертежи | около 7 ГБ | Основная часть архива |
| Releases семи форков | Датасеты, карты и `fmt.zip` для IPC | 77 ГБ, 157 файлов | [Список](docs/DATA.md) |
| Этот репозиторий | Каталог, инструкции, снимок Issues и PR | несколько МБ | Потеряется понимание, что откуда |
| [3d-scanning-external-materials-private](https://github.com/ankelkoss/3d-scanning-external-materials-private) (приватный) | Файлы без разрешения на публикацию, реестр ссылок, снимки страниц | 42 ГБ, 49 файлов | Эти файлы многие уже не отдаются |
| Папка `3d-scanning-external-materials-private` в вашем Google Drive | 7 позиций, скачанных вручную | десятки ГБ | В GitHub копий нет |

Подробная опись приватной части находится там же, в `docs/FILES.md`.

**Всё, кроме Drive, держится на одном аккаунте GitHub.** Копии на своём диске во время архивации не делались. Как сделать — в разделе 8.

## 3. Как это собиралось

| Дата (2026) | Что сделано |
|---|---|
| 2–3 декабря | Просмотрены 106 публичных репозиториев HKU-MaRS и автора R3LIVE (ziv-lin). Отобраны 69 по теме: SLAM, калибровка, реконструкция, железо, зависимости. Созданы форки; в Releases перенесены датасеты R3LIVE, Mesh-Learner, UMI-3D и карты MARSIM |
| 4 декабря | Создан приватный архив и реестр внешних ссылок, сделана проверка |
| 5 декабря | Часть файлов скачана вами вручную в Drive. Повторный аудит нашёл пробелы: драйверы Livox, зависимости, submodules, ссылки во вложенной документации. Добавлены ещё форки, снимок Issues, Docker-образ FAST_LIO |
| 7 декабря | Подтверждены все 43 дополнительных форка (GitHub ограничивал скорость их создания), исправлены две записи реестра |
| 8 декабря | Написано это руководство, весь архив перепроверен скриптом `tools/verify_archive.py` |
| 8 декабря, позже | Добавлены 22 форка: библиотеки из инструкций авторов и недостающие вложенные submodules. Цепочки submodules пройдены вглубь по закреплённым commit-ам |
| 9 декабря | Тремя ветками `pulsar-pinned` закреплены commit-ы прошивки PULSAR; в Release форка IPC сохранён `fmt.zip` |

Правила, по которым принимались решения:

- ветки и теги авторов не переписывались;
- большие уникальные файлы кладутся в Releases;
- публично выкладывалось только то, что разрешает лицензия, остальное ушло в приватный репозиторий;
- неизменённые общедоступные датасеты (KITTI, NCLT, Hilti, Replica) и крупные библиотеки (PCL, OpenCV, Eigen, Ceres, CUDA) не копировались; GTSAM позже всё же скопирован форком;
- изменённые авторами версии библиотек копировались (`ceres-solver`, `kaolin`, `gsplat`, `nerfacc`).

Первые 69 репозиториев перечислены в `repositories` файла [archive-index.json](archive-index.json), добавленные позже 65 (43 от 5 декабря и 22 от 8 декабря) — в `additional_repositories`.

## 4. Как из этого получается сканер

| Этап | Что делает | Основные проекты |
|---|---|---|
| Железо | Корпус, крепления, синхронизация датчиков | LIV_handhold_2, LIV_handhold, our_sensor_suit, UMI-3D-Hardware |
| Драйверы | Получают данные с LiDAR и камеры | livox_ros_driver, livox_ros_driver2, Livox-SDK, Livox-SDK2 |
| Калибровка | Находит взаимное положение LiDAR, камеры и IMU | FAST-Calib, FAST-Calib2, LiDAR_IMU_Init, livox_camera_calib |
| SLAM | Строит траекторию и облако точек во время съёмки | FAST-LIVO2, FAST_LIO, Voxel-SLAM, Point-LIO |
| Замыкание петель | Узнаёт уже пройденное место и убирает накопленную ошибку | STD, btc_descriptor, iBTC, LTAOM |
| Доводка карты | Уточняет готовую карту после съёмки | HBA, BALM, Global-LVBA, LAMM |
| Поверхности | Делает mesh и фотореалистичную модель | ImMesh, M2Mapping, GS-SDF, Mesh-Learner |

### С чего начинать

Это предложение по описаниям авторов. Сборка и запуск не проверялись.

1. Прочитать [LIV_handhold_2](https://github.com/ankelkoss/LIV_handhold_2): недорогой комплект на Livox Mid-360 с камерой, авторы оценивают его примерно в 700 долларов. Внутри есть CAD, драйверы и конфигурация FAST-LIVO2.
2. Если выбираете Livox Avia, смотреть [LIV_handhold](https://github.com/ankelkoss/LIV_handhold): платформа, на которой делали FAST-LIVO2, с прошивкой STM32 для синхронизации.
3. Откалибровать камеру с LiDAR через FAST-Calib или FAST-Calib2.
4. Запустить FAST-LIVO2 на тестовой записи, потом на своей.
5. Доводить карту через HBA или Global-LVBA.
6. Строить поверхности через M2Mapping или GS-SDF. Нужна видеокарта NVIDIA, авторы проверяли на CUDA 11.8.

Для тоннелей и длинных коридоров, где LiDAR «не за что зацепиться», в архиве есть iBTC (добавляет камеру к поиску петель). DALIO сделан именно под такие места, но его кода в архиве нет (раздел 5).

## 5. Чего в архиве нет, хотя может казаться, что есть

### Репозитории без кода

| Проект | Что внутри на самом деле | Как получить код |
|---|---|---|
| DALIO | README и статья | Форма запроса в README; рассматривается вручную |
| FAST-LIVO-RS | README и статья | Форма запроса в README |
| BDM | README и статья | Форма запроса в README; только для академического использования |
| SpaRV | Описание | Авторы обещают код после принятия статьи |
| multi_lidar_calib | Один заголовок в README | Кода нет |
| mapping_eval | PDF с дополнительными материалами LVBA | Кода нет |

`MultiMap`, модуль карты из DALIO, опубликован открыто и лежит в архиве.

### Библиотеки из инструкций авторов

Эти библиотеки авторы предлагают скачать из чужих репозиториев. С 8 декабря у вас есть их форки со всеми ветками и тегами:

| Форк | Кому нужен | Какую версию брать |
|---|---|---|
| [Sophus](https://github.com/ankelkoss/Sophus) | FAST-LIVO, FAST-LIVO2, FAST-LIVO2-RTK | commit `a621ff` |
| [Sophus_bitcat-tech](https://github.com/ankelkoss/Sophus_bitcat-tech) | UMI-3D | основная ветка |
| [gnss_comm](https://github.com/ankelkoss/gnss_comm) | FAST-LIVO2-RTK | основная ветка |
| [gtsam](https://github.com/ankelkoss/gtsam) | FAST-LIVO2-RTK, HBA, LAMM, STD, Voxel-SLAM и другие | тег `4.0.3` (Voxel-SLAM, LAMM, LTAOM) или `4.1.1` (HBA) |
| [IPC](https://github.com/ankelkoss/IPC) | slope_inspection | основная ветка; нужный ему `fmt.zip` — в [Release форка](https://github.com/ankelkoss/IPC/releases/tag/v0.1) |
| [osqp](https://github.com/ankelkoss/osqp) | IPC, slope_inspection | ниже 0.6.3, например тег `v0.6.2` |
| [qdldl](https://github.com/ankelkoss/qdldl) | приходит вместе с osqp как submodule | slope_inspection просит ниже 0.1.7 |
| [osqp-eigen](https://github.com/ankelkoss/osqp-eigen) | IPC, slope_inspection | основная ветка |
| [geometry2](https://github.com/ankelkoss/geometry2) | Point-LIO | ветка `throttle-tf-repeated-data-error` |

Например, нужный Sophus:

```powershell
git clone https://github.com/ankelkoss/Sophus C:\3d\Sophus
```

```powershell
git -C C:\3d\Sophus checkout a621ff
```

**`fmt.zip` для IPC.** README проекта IPC просит скачать fmt готовым архивом из своего Release. Копия лежит в [Release вашего форка](https://github.com/ankelkoss/IPC/releases/tag/v0.1). Внутри fmt на commit `3a951a66cb` (декабрь 2021) с одной добавленной строкой в `CMakeLists.txt`: `set(POSITION_INDEPENDENT_CODE ON)`. Форк `fmt` этот архив не заменяет, пока вы сами не добавите эту строку. Скачать:

```powershell
gh release download v0.1 -R ankelkoss/IPC -D C:\3d\ipc-fmt
```

Не скопированы PCL, OpenCV, Eigen, Ceres, ROS, CUDA и обычные системные пакеты: большие известные проекты.

### Submodules

Все submodules, на которые ссылаются архивные проекты, включая вложенные, теперь есть в ваших форках. Список прямых ссылок — в [docs/DEPENDENCIES.md](docs/DEPENDENCIES.md).

**Про прошивку PULSAR.** Три commit-а, на которые она ссылается, у авторов не лежат ни на одной ветке или теге. В ваших форках для них созданы ветки `pulsar-pinned`:

| Форк | Commit | Путь внутри PULSAR_PX4 |
|---|---|---|
| [Matrix](https://github.com/ankelkoss/Matrix) | `84014f10b9` | `src/lib/matrix` |
| [ecl](https://github.com/ankelkoss/ecl) | `5ead6fbf47` | `src/lib/ecl` |
| [c_library_v2](https://github.com/ankelkoss/c_library_v2) | `c9d8422aea` | `mavlink/include/mavlink/v2.0` |

Благодаря этим веткам commit-ы попадают и в копию `git clone --mirror` (раздел 8.5). Не удаляйте их.

### Данные, которые не получены или сознательно пропущены

- 19 записей `.bag` из FAST-LIVO2-Dataset: Google Drive отвечал «Quota exceeded»;
- папка LVBA-Dataset: большой объём;
- Docker-образ `alexwanwan/mesh_learner`: 13,6 ГБ в сжатом виде;
- веса трёх политик UMI-3D на Hugging Face, около 3,1 ГБ каждая;
- файлы на Baidu и других сайтах с обязательным входом;
- мёртвые ссылки: по ним сохранены только снимок страницы и ответ сервера.

Решение по каждой из 108 ссылок записано в [external-materials.md](external-materials.md).

## 6. На чём всё это собирается

Почти весь код рассчитан на Linux и ROS 1. Версии из инструкций авторов:

| Проект | Система | Особые требования |
|---|---|---|
| FAST_LIO | Ubuntu 16.04 и новее, ROS Melodic и новее | livox_ros_driver |
| FAST-LIVO2 | Ubuntu 18.04–20.04 | Sophus `a621ff`, [rpg_vikit](https://github.com/ankelkoss/rpg_vikit) (версия xuankuzcr) |
| FAST-LIVO | Ubuntu 16.04–20.04 | Sophus `a621ff`, [rpg_vikit_uzh-rpg](https://github.com/ankelkoss/rpg_vikit_uzh-rpg), livox_ros_driver |
| Voxel-SLAM | Ubuntu 20.04, ROS Noetic | PCL 1.10, Eigen 3.3.7, GTSAM 4.0.3, livox_ros_driver |
| Point-LIO | Ubuntu 20.04, Noetic | livox_ros_driver |
| HBA | Ubuntu 18.04 или 20.04 | PCL 1.10, Eigen 3.3.7, GTSAM 4.1.1 |
| LAMM | Ubuntu 20.04, Noetic | GTSAM 4.0.3 с Eigen 3.3.7, Ceres 2.1 и новее |
| STD | Ubuntu 18.04 или 20.04 | GTSAM 4.x, Ceres 2.1 и новее |
| LTAOM | Ubuntu 18.04, Melodic | GTSAM 4.0.3 с доработками из README, Ceres 1.14 |
| LiDAR_IMU_Init | Ubuntu 18.04 и новее | Ceres 2.0.0 (лежит в Release форка) |
| GS-SDF, M2Mapping | Ubuntu 20.04 | CUDA 11.8; ROS нужен только для визуализации |

Практический вывод: основная общая платформа — Ubuntu 20.04 с ROS Noetic. Поддержка обоих закончилась в 2025 году, пакеты со временем станет труднее ставить. Когда соберёте рабочее окружение, сохраните его образом (Docker или диск целиком).

Две тонкости с драйверами Livox:

- старые лидары (Avia, Mid-40, Mid-100) работают с `livox_ros_driver`, Mid-360 и HAP — с `livox_ros_driver2`;
- `livox_ros_driver_for_R2LIVE` и модифицированные драйверы внутри LIV_handhold меняют метки времени для синхронизации. Это не то же самое, что официальный драйвер.

## 7. Лицензии: что нельзя брать в продукт

Это не юридическая консультация. Перед продажей чего-либо покажите список юристу.

| Группа | Проекты | Что это значит |
|---|---|---|
| Только некоммерческое использование | датасет R3LIVE (CC BY-NC-SA 4.0), датасет Mesh-Learner (CC BY-NC 4.0), `simple-knn` (лицензия Gaussian Splatting), `kaolin-wisp` (лицензия NVIDIA), часть `kaolin` в папке `kaolin/non_commercial` | В коммерческом продукте использовать нельзя |
| Авторы пишут «только академическое» или «личное и академическое» | FAST-LIVO, M-detector, r3live, ImMesh, STD, код BDM | За коммерческой лицензией обращаются к авторам, адреса в README |
| GPL-2.0 или GPL-3.0 | большинство SLAM, калибровки и железа HKU-MaRS; `gnss_comm`, модели `FlightGear-*` | Распространяя продукт с этим кодом, придётся открыть исходники |
| Лицензии в LICENSE нет, но README называет GPLv2 | ImMesh, VoxelMap, lidar_car_platfrom, rxlive_handheld | Уточнить у авторов |
| Противоречие | LTAOM: файл LICENSE — Apache-2.0, README — GPLv2 | Уточнить у авторов |
| Лицензия не указана | btc_descriptor, LAMM, DALIO, FAST-LIVO-RS, My_solidworks (кроме подпапки livox_handhold), gsplat_cpp, kaolin_wisp_cpp, nerfacc_cpp, tcnn_binding, ply_utils, llog, `IPC`, `Sophus_bitcat-tech` и другие | По умолчанию все права у автора |
| Разрешительные | Global-LVBA (MIT), SUPER-Hardware (MIT), UMI-3D-Hardware (Apache-2.0), датасеты UMI-3D (MIT), драйверы и SDK Livox (MIT), nerfacc (MIT), gsplat (Apache-2.0), Sophus (MIT), GTSAM (BSD, внутри есть сторонний код со своими условиями), osqp и qdldl (Apache-2.0), osqp-eigen (BSD-3) | Можно использовать с сохранением уведомлений |

Лицензия каждого репозитория по данным GitHub есть в [README.md](README.md). GitHub видит только файл LICENSE, поэтому README проекта проверяйте тоже.

## 8. Как восстановить

Понадобятся [Git](https://git-scm.com), [GitHub CLI](https://cli.github.com) (`gh auth login` под своим аккаунтом) и Python 3. Команды ниже для PowerShell в Windows.

Сначала скачать этот репозиторий со скриптами:

```powershell
git clone -c core.autocrlf=false https://github.com/ankelkoss/3d-scanning-archive C:\3d\catalog
```

### 8.1. Проект вместе с submodules, когда оригиналы исчезли

Обычный `git clone --recurse-submodules` идёт за submodules по адресам авторов, а не в ваши форки. Файл [tools/archive-mirrors.gitconfig](tools/archive-mirrors.gitconfig) подменяет адреса на ваши. Пишите адрес оригинала, Git сам перенаправит:

```powershell
git -c include.path=C:/3d/catalog/tools/archive-mirrors.gitconfig -c core.longpaths=true clone --recurse-submodules https://github.com/hku-mars/M2Mapping C:\3d\M2Mapping
```

Проверено 8 декабря пробным клонированием:

| Проект | Submodules из ваших форков | Что пришло извне |
|---|---|---|
| FAST_LIO, Global-LVBA | 1 из 1 | ничего |
| M2Mapping | 18 из 18 | ничего |
| GS-SDF | 13 из 13 | ничего |
| osqp, тег `v0.6.2` | 1 из 1 | ничего |
| OpticalFlow | 1 из 1 | ничего |
| PX4-FlightGear-Bridge | 4 из 4 | ничего |
| libuavcan, версия из PULSAR | 3 из 3 | ничего |
| PULSAR | см. ниже | |

Остальные проекты с submodules так не проверялись. Повторяйте ключ `-c include.path=...` и при последующих `git submodule update`. Глобальные настройки Git не меняются.

**PULSAR одной командой не клонируется.** Внутри `c_library_v2` у самих авторов есть вложенная ссылка `mavlink-generator` без адреса, и Git на ней останавливается. Берите по уровням, без `--recurse-submodules`:

```powershell
git -c include.path=C:/3d/catalog/tools/archive-mirrors.gitconfig -c core.longpaths=true clone https://github.com/hku-mars/PULSAR C:\3d\PULSAR
```

```powershell
git -c include.path=C:/3d/catalog/tools/archive-mirrors.gitconfig -c core.longpaths=true -C C:\3d\PULSAR submodule update --init
```

```powershell
git -c include.path=C:/3d/catalog/tools/archive-mirrors.gitconfig -c core.longpaths=true -C C:\3d\PULSAR\3-PX4_Firmware\PULSAR_PX4 submodule update --init
```

Так все 13 прямых submodules прошивки приходят из ваших форков. Вложенные в них берутся ещё одной командой. Из прямых submodules в ней нет только `c_library_v2`, на котором Git останавливается:

```powershell
git -c include.path=C:/3d/catalog/tools/archive-mirrors.gitconfig -c core.longpaths=true -C C:\3d\PULSAR\3-PX4_Firmware\PULSAR_PX4 submodule update --init --recursive -- src/drivers/uavcan/libuavcan Tools/jMAVSim Tools/sitl_gazebo src/lib/matrix src/lib/ecl boards/atlflight/cmake_hexagon src/drivers/gps/devices src/modules/micrortps_bridge/micro-CDR platforms/nuttx/NuttX/nuttx platforms/nuttx/NuttX/apps platforms/qurt/dspal Tools/flightgear_bridge
```

При проверке 8 декабря так получены 22 submodule прошивки, все на нужных commit-ах и только из ваших форков. Не получить лишь `mavlink-generator` внутри `c_library_v2`: у него нет адреса.

Несколько названий отличаются:

| Адрес в проектах | Ваш форк |
|---|---|
| `uzh-rpg/rpg_vikit` | `rpg_vikit_uzh-rpg` (имя `rpg_vikit` занято версией xuankuzcr) |
| `jianhengLiu/ROG-Map` | `ROG-Map`, ветка `neural_mapping` |
| `PX4/uavcan` | `uavcan` (у авторов теперь `PX4/libuavcan`) |
| `PX4/sitl_gazebo` | `sitl_gazebo` (теперь `PX4/PX4-SITL_gazebo-classic`) |
| `PX4/Matrix`, `PX4/ecl`, `PX4/GpsDrivers` | `Matrix`, `ecl`, `GpsDrivers` (теперь с префиксом `PX4-`) |
| `bitcat-tech/Sophus` | `Sophus_bitcat-tech` (имя `Sophus` занято версией strasdat) |
| `PX4/OpticalFlow`, `PX4/PX4-OpticalFlow` | `OpticalFlow` |
| `robotology/osqp-eigen`, `gbionics/osqp-eigen` | `osqp-eigen` |
| `oxfordcontrol/qdldl` (старые версии osqp) | `qdldl` |
| `UAVCAN/dsdl`, `UAVCAN/pyuavcan` (старый libuavcan) | `DSDL`, `pydronecan` |
| `PX4/klt_feature_tracker` | `klt_feature_tracker`, ветка `pr-cmake` (добавлена из копии PX4) |

Git подменяет адрес по его началу. Если чужой репозиторий называется похоже на архивный и не клонируется с этим файлом, уберите ключ `-c include.path=...` или допишите исключение, как в конце файла.

### 8.2. Файлы из Releases

Скачать весь Release, например записи для STD из приватного архива:

```powershell
gh release download external-hku-mars-std -R ankelkoss/3d-scanning-external-materials-private -D C:\3d\std
```

Проверить контрольные суммы и склеить большие файлы из частей:

```powershell
powershell -ExecutionPolicy Bypass -File C:\3d\catalog\tools\restore-and-verify.ps1 -Dir C:\3d\std
```

Скрипт понимает все форматы архива, ничего не удаляет и пишет `OK` напротив каждого целого файла. Для склейки нужно свободное место размером с итоговый файл.

### 8.3. Docker-образ FAST_LIO

Лежит в приватном Release `external-hku-mars-fast-lio`, файл `kenny0407_marslab_fastlio2_latest.oci.tar`. Это готовое окружение из README FAST_LIO.

```powershell
docker load -i kenny0407_marslab_fastlio2_latest.oci.tar
```

**Загрузка образа не проверялась.** Команда рассчитана на Docker 25 и новее. Если не примет формат, есть запасной способ через `skopeo`, он записан в манифесте рядом с файлом.

### 8.4. Issues и обсуждения авторов

Форки их не копируют, а там часто лежат решения проблем сборки. Снимок от 5 декабря — в [upstream-issues](upstream-issues/README.md). Выгрузить заголовки в текстовый файл (из папки `C:\3d\catalog`):

```powershell
python -X utf8 -c "import gzip,json; d=json.load(gzip.open('upstream-issues/FAST_LIO.json.gz','rt',encoding='utf-8')); [print(i['number'], i['state'], i['title']) for i in d['issues_and_prs']]" > FAST_LIO-issues.txt
```

Тексты лежат в поле `body`, ответы — в `issue_comments`.

### 8.5. Копия всего на свой диск

Нужно примерно 130 ГБ: около 7 ГБ кода, 77 ГБ публичных и 42 ГБ приватных файлов. Все репозитории с историей (запускать из `C:\3d\catalog`):

```powershell
$i = Get-Content -Raw -Encoding UTF8 archive-index.json | ConvertFrom-Json; @($i.repositories) + @($i.additional_repositories) | ForEach-Object { git clone --mirror $_.fork_url "C:\3d\mirrors\$($_.name).git" }
```

Приватный репозиторий и все его Releases:

```powershell
git clone -c core.autocrlf=false https://github.com/ankelkoss/3d-scanning-external-materials-private C:\3d\private
```

```powershell
gh release list -R ankelkoss/3d-scanning-external-materials-private -L 100 --json tagName -q '.[].tagName' | ForEach-Object { gh release download $_ -R ankelkoss/3d-scanning-external-materials-private -D "C:\3d\private-files\$_" }
```

Публичные файлы скачиваются так же, репозитории и теги перечислены в [docs/DATA.md](docs/DATA.md). Папку из Google Drive скачайте отдельно.

## 9. Как проверить, что всё на месте

Раз в полгода-год, из `C:\3d\catalog`:

```powershell
python tools\verify_archive.py --private C:\3d\private
```

Скрипт только читает. Он сверяет ветки и теги всех 134 форков, файлы Releases, снимок Issues, реестр ссылок и снимки страниц, а в конце пишет `PASS` или список ошибок. 9 декабря результат был `PASS`: 1823 ветки и тега, 157 публичных файлов, 110 приватных assets, 43 снимка страниц. Отдельно проверяются четыре защитные ветки, добавленные в архив.

Эталон для публичных файлов (`docs/public-assets.json`) составлен 8 декабря и сверен с контрольными суммами, опубликованными вместе с файлами при загрузке, и с отчётом прошлого аудита: все 88 файлов и частей совпали. 9 декабря в эталон добавлены три файла из Release форка IPC.

Скрипт не проверяет Google Drive, сами скачанные байты (сверяются суммы, которые считает GitHub) и появление новых версий у авторов.

Более подробное задание для независимой проверки лежит в приватном репозитории, `docs/CHECK-TZ.md`.

### Чего не делать

- Не нажимать «Sync fork» → «Discard commits» и не делать force push в форки: пропадёт зафиксированное состояние.
- Не удалять форки и Releases, пока нет своей копии.
- Не удалять защитные ветки: `pr-cmake` в `klt_feature_tracker` и `pulsar-pinned` в `Matrix`, `ecl`, `c_library_v2`. Только они удерживают нужные commit-ы.
- Не делать приватный репозиторий публичным.
- При клонировании приватного репозитория оставлять `core.autocrlf=false`, иначе суммы снимков не сойдутся.

Обновления авторов можно забирать отдельной веткой. Например, у `c_library_v2` ветка `master` уже ушла вперёд.

## 10. Как читать реестр ссылок

Реестр лежит в приватном репозитории: `source-links.json`, его таблица `source-links.csv` (открывается в Excel) и `transfers.json` со списком перенесённых файлов.

| Статус | Значение |
|---|---|
| `downloaded` | Файлы получены и лежат в приватном Release |
| `partially-downloaded` | Получена только часть |
| `duplicate` | Те же данные уже есть в другом Release |
| `metadata-only` | Сохранены страница и ответ сервера, отдельного файла по ссылке нет |
| `authentication-required` | Нужен вход или разрешение автора |
| `stored-in-drive` | Скачано вами вручную, лежит только в Drive |
| `unavailable` | Удалено, ошибка или вместо файла приходит страница |

`id` записи — первые 16 знаков SHA-256 от ссылки. Исключение одно: у записи STD `cb31768724fb222c` сумма посчитана от первоначального варианта ссылки с лишним хвостом, он сохранён в поле `id_source_url`. Номер не меняли, потому что на него ссылаются опубликованные манифесты.

## 11. Что осталось недоделанным

- [ ] Скопировать 19 записей FAST-LIVO2-Dataset в свой Drive («Создать копию»), пока ссылка жива.
- [ ] Сделать копию архива на диск (раздел 8.5).
- [ ] Решить, нужны ли вам файлы, которые есть только в Drive, и сделать им вторую копию.
- [ ] Запросить код DALIO, FAST-LIVO-RS или BDM, если он понадобится.
- [ ] Собрать выбранный стек и сохранить готовое окружение.

## 12. Словарь

| Слово | Значение |
|---|---|
| LiDAR | Лазерный датчик расстояния, выдаёт облако точек |
| IMU | Датчик ускорений и поворотов |
| SLAM | Построение карты с одновременным определением своего положения |
| LIO / LIVO | Одометрия по LiDAR и IMU / по LiDAR, IMU и камере |
| Калибровка | Измерение взаимного положения и задержек датчиков |
| Loop closure | Узнавание уже пройденного места |
| Bundle adjustment | Совместное уточнение всех поз и карты |
| Mesh | Поверхность из треугольников |
| ROS Bag (`.bag`) | Запись всех потоков датчиков, её можно проигрывать вместо реального сканера |
| Fork, submodule | Копия репозитория на GitHub; вложенный репозиторий внутри проекта |
| Release, asset | Раздел GitHub для больших файлов; отдельный файл в нём |
| SHA-256 | Контрольная сумма: если совпала, файл не изменился |
