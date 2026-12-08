# Все репозитории архива: что даёт каждый и что ему нужно

Имя в таблице ведёт в ваш форк. Адрес оригинала, лицензия, ветки и теги — в [README.md](../README.md) и [archive-index.json](../archive-index.json). Сведения о том, что проект делает и чего требует, взяты из README и файлов сборки авторов; сами проекты не запускались.

Значимость для портативного сканера (оценка, а не мнение авторов):

- **ядро** — понадобится почти наверняка;
- **по задаче** — для конкретной функции или датчика;
- **справка** — изучить идеи, взять чертежи или данные;
- **пусто** — в репозитории нет кода.

## Железо

| Проект | Что внутри | Датчики | Значимость |
|---|---|---|---|
| [LIV_handhold_2](https://github.com/ankelkoss/LIV_handhold_2) | LIV-Eye: CAD, драйверы, конфигурация FAST-LIVO2 | Mid-360, камера Hikvision | ядро |
| [LIV_handhold](https://github.com/ankelkoss/LIV_handhold) | Платформа FAST-LIVO2: CAD, STM32, проводка, драйверы, вариант для дрона | Avia или Mid-360, камера | ядро |
| [Handheld_ws](https://github.com/ankelkoss/Handheld_ws) | Рабочее пространство ROS: драйверы Livox и камеры, программа STM32 для синхронизации | Livox, камера Hik | по задаче |
| [our_sensor_suit](https://github.com/ankelkoss/our_sensor_suit) | STL простого ручного комплекта из статьи FAST-LIVO | как в статье | справка |
| [UMI-3D-Hardware](https://github.com/ankelkoss/UMI-3D-Hardware) | Список деталей, CAD/STL, синхронизатор, драйверы | Mid-360, камера | по задаче |
| [rxlive_handheld](https://github.com/ankelkoss/rxlive_handheld) | CAD/STL устройства для R2LIVE и R3LIVE | Avia, камера FLIR | справка |
| [Livox_handheld](https://github.com/ankelkoss/Livox_handheld) | SolidWorks и STL для печати | Mid-40 | справка |
| [My_solidworks](https://github.com/ankelkoss/My_solidworks) | Модели автора R3LIVE: ручной сканер, квадрокоптер, держатель экрана | Mid-40 | справка |
| [lidar_car_platfrom](https://github.com/ankelkoss/lidar_car_platfrom) | Наземная тележка с пятью лидарами | Mid-100 и 4 Mid-40 | справка |
| [SUPER-Hardware](https://github.com/ankelkoss/SUPER-Hardware) | Рама и детали быстрого дрона | Mid-360 | справка |
| [PULSAR](https://github.com/ankelkoss/PULSAR) | Самовращающийся дрон: CAD, электроника, свой вариант FAST-LIO2 | Avia | справка |
| [PULSAR_PX4](https://github.com/ankelkoss/PULSAR_PX4) | Прошивка PX4 для PULSAR | | справка |

## Драйверы и SDK

| Проект | Что это | Кому нужен | Значимость |
|---|---|---|---|
| [livox_ros_driver](https://github.com/ankelkoss/livox_ros_driver) | Официальный драйвер ROS 1 первого поколения | FAST_LIO, FAST-LIVO, Point-LIO, Voxel-SLAM, r3live, калибровки и другие | ядро (Avia, Mid-40) |
| [Livox-SDK](https://github.com/ankelkoss/Livox-SDK) | Библиотека под первый драйвер | livox_ros_driver | ядро (Avia, Mid-40) |
| [livox_ros_driver2](https://github.com/ankelkoss/livox_ros_driver2) | Драйвер для ROS 1 и ROS 2 | Mid-360, HAP | ядро (Mid-360) |
| [Livox-SDK2](https://github.com/ankelkoss/Livox-SDK2) | Библиотека под второй драйвер | livox_ros_driver2 | ядро (Mid-360) |
| [livox_ros_driver_for_R2LIVE](https://github.com/ankelkoss/livox_ros_driver_for_R2LIVE) | Драйвер с исправленными метками времени | r2live, r3live | по задаче |

## Калибровка

| Проект | Что калибрует | Особенности | Значимость |
|---|---|---|---|
| [FAST-Calib](https://github.com/ankelkoss/FAST-Calib) | LiDAR–камера по мишени | Начальное приближение не нужно; мишень из velo2cam | ядро |
| [FAST-Calib2](https://github.com/ankelkoss/FAST-Calib2) | LiDAR–камера по мишени с отражающими кольцами | Для «шумных» лидаров, включая Mid-360 и Avia | ядро |
| [LiDAR_IMU_Init](https://github.com/ankelkoss/LiDAR_IMU_Init) | LiDAR–IMU, включая задержку по времени | Без мишени; Ceres 2.0.0 есть в Release | ядро при внешнем IMU |
| [livox_camera_calib](https://github.com/ankelkoss/livox_camera_calib) | LiDAR–камера без мишени, по краям сцены | Плотные лидары | по задаче |
| [mlcc](https://github.com/ankelkoss/mlcc) | Несколько лидаров и камер | Без мишени | по задаче |
| [velo2cam_calibration](https://github.com/ankelkoss/velo2cam_calibration) | LiDAR–камера по мишени (сторонний) | Основа мишени FAST-Calib | справка |
| [multi_lidar_calib](https://github.com/ankelkoss/multi_lidar_calib) | | Только заголовок в README | пусто |

## SLAM и одометрия

| Проект | Что делает | Датчики | Что нужно | Значимость |
|---|---|---|---|---|
| [FAST-LIVO2](https://github.com/ankelkoss/FAST-LIVO2) | Цветное облако точек по LiDAR, IMU и камере | Avia и другие, с камерой | rpg_vikit, Sophus | ядро |
| [FAST_LIO](https://github.com/ankelkoss/FAST_LIO) | Одометрия LiDAR–IMU, основа семейства | Livox, Velodyne, Ouster | livox_ros_driver, ikd-Tree | ядро |
| [Voxel-SLAM](https://github.com/ankelkoss/Voxel-SLAM) | Полный SLAM с петлями и несколькими сессиями | Avia, Mid-360, Hesai | GTSAM, livox_ros_driver | ядро |
| [Point-LIO](https://github.com/ankelkoss/Point-LIO) | Одометрия для резких движений и вибрации | Livox, спиннинговые | livox_ros_driver | по задаче |
| [FAST-LIVO2-RTK](https://github.com/ankelkoss/FAST-LIVO2-RTK) | FAST-LIVO2 с привязкой по RTK/GNSS | плюс приёмник RTK | rpg_vikit, Sophus, gnss_comm, GTSAM | по задаче (улица) |
| [FAST_LIO_LOCALIZATION](https://github.com/ankelkoss/FAST_LIO_LOCALIZATION) | Определение места на готовой карте | как у FAST_LIO | Open3D | по задаче |
| [LTAOM](https://github.com/ankelkoss/LTAOM) | LIO с петлями и объединением сессий | Livox, Velodyne, Ouster | GTSAM, Ceres 1.14 | по задаче |
| [UMI-3D](https://github.com/ankelkoss/UMI-3D) | SLAM и обработка записей UMI-3D | Mid-360 и камера «рыбий глаз» | свой Sophus | по задаче |
| [FAST-LIVO](https://github.com/ankelkoss/FAST-LIVO) | Предшественник FAST-LIVO2 | Livox и камера с аппаратной синхронизацией | rpg_vikit_uzh-rpg, Sophus | справка |
| [r3live](https://github.com/ankelkoss/r3live) | Цветная карта и mesh | Livox, камера | livox_ros_driver | справка |
| [r2live](https://github.com/ankelkoss/r2live) | Предшественник r3live | Livox, камера | Ceres | справка |
| [loam_livox](https://github.com/ankelkoss/loam_livox) | Ранняя одометрия для узкого поля зрения | Mid-40, Mid-100 | Ceres | справка |
| [decentralized_loam](https://github.com/ankelkoss/decentralized_loam) | Несколько лидаров одновременно | Mid-40, Mid-100 | Ceres | справка |
| [Swarm-LIO2](https://github.com/ankelkoss/Swarm-LIO2) | Одометрия роя дронов | Livox | GTSAM | справка |
| [livox_mapping](https://github.com/ankelkoss/livox_mapping) | Картографирование от производителя Livox | Livox | | справка |
| [LINS](https://github.com/ankelkoss/LINS---LiDAR-inertial-SLAM) | LiDAR-IMU SLAM для наземных роботов | Velodyne VLP-16 | GTSAM | справка |
| [rpg_svo_pro_open](https://github.com/ankelkoss/rpg_svo_pro_open) | SVO Pro, полупрямая визуальная одометрия; идеи использованы в FAST-LIVO | камера | GTSAM | справка |
| [DALIO](https://github.com/ankelkoss/DALIO) | LIO для вырожденной геометрии (тоннели) | | код по запросу | пусто |
| [FAST-LIVO-RS](https://github.com/ankelkoss/FAST-LIVO-RS) | LIVO для камер с rolling shutter | | код по запросу | пусто |

## Замыкание петель

| Проект | Что делает | Значимость |
|---|---|---|
| [STD](https://github.com/ankelkoss/STD) | Распознавание мест по треугольным дескрипторам | по задаче |
| [btc_descriptor](https://github.com/ankelkoss/btc_descriptor) | Развитие STD с бинарным дескриптором | по задаче |
| [iBTC](https://github.com/ankelkoss/iBTC) | То же плюс камера: длинные коридоры | по задаче |

## Доводка карты после съёмки

| Проект | Что делает | Значимость |
|---|---|---|
| [HBA](https://github.com/ankelkoss/HBA) | Иерархическая оптимизация больших карт | ядро |
| [BALM](https://github.com/ankelkoss/BALM) | Bundle adjustment по LiDAR | по задаче |
| [Global-LVBA](https://github.com/ankelkoss/Global-LVBA) | Уточнение карты и поз камеры после FAST-LIVO2 (нужен submodule SiftGPU) | ядро при камере |
| [LAMM](https://github.com/ankelkoss/LAMM) | Слияние карт из разных заходов | по задаче |

## Поверхности и внешний вид

| Проект | Что делает | Что нужно | Значимость |
|---|---|---|---|
| [M2Mapping](https://github.com/ankelkoss/M2Mapping) | Нейронная реконструкция поверхности и рендеринг | CUDA, submodules | по задаче |
| [GS-SDF](https://github.com/ankelkoss/GS-SDF) | Gaussian Splatting плюс SDF | CUDA, submodules | по задаче |
| [ImMesh](https://github.com/ankelkoss/ImMesh) | Mesh прямо во время съёмки | livox_ros_driver, CGAL | по задаче |
| [Mesh-Learner](https://github.com/ankelkoss/Mesh-Learner) | Текстурирование mesh | CUDA, Torch | по задаче |
| [ImMesh_release](https://github.com/ankelkoss/ImMesh_release) | Картинки и демонстрации ImMesh | | справка |
| [SpaRV](https://github.com/ankelkoss/SpaRV) | Разреженные воксели излучения | код ещё не опубликован | пусто |

## Карты занятости и обработка облаков

| Проект | Что делает | Значимость |
|---|---|---|
| [VoxelMap](https://github.com/ankelkoss/VoxelMap) | Вероятностная воксельная карта из плоскостей | по задаче |
| [M-detector](https://github.com/ankelkoss/M-detector) | Отсев движущихся объектов (людей, машин) | по задаче |
| [ROG-Map](https://github.com/ankelkoss/ROG-Map) | Карта занятости вокруг робота; ветка `neural_mapping` нужна M2Mapping | по задаче |
| [D-Map](https://github.com/ankelkoss/D-Map) | Карта занятости без трассировки лучей | справка |
| [MultiMap](https://github.com/ankelkoss/MultiMap) | Модуль карты из DALIO | справка |
| [BDM](https://github.com/ankelkoss/BDM) | Граничная карта занятости; код по запросу | пусто |

## Базовые библиотеки

| Проект | Что это | Кто использует | Значимость |
|---|---|---|---|
| [ikd-Tree](https://github.com/ankelkoss/ikd-Tree) | Обновляемое k-d дерево | submodule FAST_LIO | ядро |
| [IKFoM](https://github.com/ankelkoss/IKFoM) | Фильтр Калмана на многообразиях | семейство FAST-LIO | справка |
| [rpg_vikit](https://github.com/ankelkoss/rpg_vikit) | Модели камер и математика, версия xuankuzcr | FAST-LIVO2, FAST-LIVO2-RTK | ядро |
| [rpg_vikit_uzh-rpg](https://github.com/ankelkoss/rpg_vikit_uzh-rpg) | Оригинальный Vikit | FAST-LIVO | по задаче |

## Внешние библиотеки из инструкций авторов

Это чужие библиотеки, скопированные, чтобы сборка не зависела от их адресов.

| Проект | Что это | Кому нужен | Значимость |
|---|---|---|---|
| [Sophus](https://github.com/ankelkoss/Sophus) | Группы Ли для C++; брать commit `a621ff` | FAST-LIVO, FAST-LIVO2, FAST-LIVO2-RTK | ядро |
| [Sophus_bitcat-tech](https://github.com/ankelkoss/Sophus_bitcat-tech) | Другая версия Sophus | UMI-3D | по задаче |
| [gtsam](https://github.com/ankelkoss/gtsam) | Факторные графы; версии 4.0.3 и 4.1.1 в тегах | HBA, Voxel-SLAM, LAMM, STD, LTAOM и другие | ядро |
| [gnss_comm](https://github.com/ankelkoss/gnss_comm) | Сырые измерения GNSS | FAST-LIVO2-RTK | по задаче (улица) |
| [geometry2](https://github.com/ankelkoss/geometry2) | tf2 с доработкой против спама в логе | Point-LIO | по задаче |
| [IPC](https://github.com/ankelkoss/IPC) | Планирование и управление квадрокоптером; в Release лежит нужный ему `fmt.zip` | slope_inspection | справка |
| [osqp](https://github.com/ankelkoss/osqp), [qdldl](https://github.com/ankelkoss/qdldl), [osqp-eigen](https://github.com/ankelkoss/osqp-eigen) | Решатель квадратичных задач и обёртка для Eigen | IPC, slope_inspection | справка |

## Симуляция, применения, инструменты

| Проект | Что это | Значимость |
|---|---|---|
| [MARSIM](https://github.com/ankelkoss/MARSIM) | Симулятор LiDAR с картами в Releases | по задаче |
| [slope_inspection](https://github.com/ankelkoss/slope_inspection) | Обследование склонов дроном: пример полного прикладного комплекса | справка |
| [UMI-3D-Policy](https://github.com/ankelkoss/UMI-3D-Policy) | Обучение манипулятора по данным UMI-3D | справка |
| [rviz_map_plugin](https://github.com/ankelkoss/rviz_map_plugin) | Показ mesh в RViz; просят GS-SDF и M2Mapping | по задаче |
| [rviz_fps_plugin](https://github.com/ankelkoss/rviz_fps_plugin) | Камера «от первого лица» в RViz; просят GS-SDF и M2Mapping | по задаче |
| [viral_eval](https://github.com/ankelkoss/viral_eval) | Скрипты MATLAB для оценки ошибки на датасете NTU VIRAL | справка |
| [mapping_eval](https://github.com/ankelkoss/mapping_eval) | PDF с материалами LVBA | пусто |

## Датасеты и каталоги

| Проект | Что это |
|---|---|
| [r3live_dataset](https://github.com/ankelkoss/r3live_dataset) | Описание 14 записей R3LIVE, сами файлы в Release |
| [UMI-3D-Dataset](https://github.com/ankelkoss/UMI-3D-Dataset) | Каталог датасетов и моделей UMI-3D |
| [r3live_preview](https://github.com/ankelkoss/r3live_preview) | Описание результатов R3LIVE |
| [SLAM-HKU-MaRS-LAB](https://github.com/ankelkoss/SLAM-HKU-MaRS-LAB) | Список работ лаборатории: отсюда удобно искать новое |

## Части для M2Mapping, GS-SDF и их окружения

Все подтягиваются как submodules, отдельно ставить не нужно. Кто кого тянет, видно в [DEPENDENCIES.md](DEPENDENCIES.md).

| Проект | Что это |
|---|---|
| [kaolin_wisp_cpp](https://github.com/ankelkoss/kaolin_wisp_cpp), [kaolin](https://github.com/ankelkoss/kaolin), [kaolin-wisp](https://github.com/ankelkoss/kaolin-wisp) | Нейронные поля: обёртка C++, авторская версия Kaolin, исходная библиотека NVIDIA |
| [tcnn_binding](https://github.com/ankelkoss/tcnn_binding), [tiny-cuda-nn](https://github.com/ankelkoss/tiny-cuda-nn) | Быстрые нейросети на CUDA |
| [nerfacc_cpp](https://github.com/ankelkoss/nerfacc_cpp), [nerfacc](https://github.com/ankelkoss/nerfacc) | Ускорение объёмного рендеринга |
| [gsplat_cpp](https://github.com/ankelkoss/gsplat_cpp), [gsplat](https://github.com/ankelkoss/gsplat), [simple-knn](https://github.com/ankelkoss/simple-knn) | Gaussian Splatting для GS-SDF |
| [ply_utils](https://github.com/ankelkoss/ply_utils), [llog](https://github.com/ankelkoss/llog) | Чтение PLY и журналирование |
| [CuMCubes](https://github.com/ankelkoss/CuMCubes) | Marching Cubes на CUDA: поверхность из SDF |
| [cub](https://github.com/ankelkoss/cub), [glm](https://github.com/ankelkoss/glm) | Библиотеки внутри kaolin и gsplat |
| [pycolmap](https://github.com/ankelkoss/pycolmap), [tensorf](https://github.com/ankelkoss/tensorf), [barf](https://github.com/ankelkoss/barf), [tineuvox](https://github.com/ankelkoss/tineuvox), [kplanes](https://github.com/ankelkoss/kplanes) | Примеры и тесты скорости внутри nerfacc |
| [SiftGPU](https://github.com/ankelkoss/SiftGPU) | Поиск особых точек на GPU, submodule Global-LVBA |
| [cutlass](https://github.com/ankelkoss/cutlass), [fmt](https://github.com/ankelkoss/fmt), [cmrc](https://github.com/ankelkoss/cmrc) | Вложенные части tiny-cuda-nn |
| [pytorch-ssim](https://github.com/ankelkoss/pytorch-ssim) | Метрика качества картинки внутри barf |
| [ceres-solver](https://github.com/ankelkoss/ceres-solver) | Версия Ceres автора R3LIVE под Windows и Visual Studio 2017 |

## Части прошивки PULSAR_PX4

Нужны, только если будете собирать прошивку дрона PULSAR. Для ручного сканера не требуются.

| Проект | Что это |
|---|---|
| [NuttX](https://github.com/ankelkoss/NuttX), [NuttX-apps](https://github.com/ankelkoss/NuttX-apps) | Операционная система реального времени |
| [c_library_v2](https://github.com/ankelkoss/c_library_v2), [uavcan](https://github.com/ankelkoss/uavcan), [micro-CDR](https://github.com/ankelkoss/micro-CDR) | Протоколы связи |
| [ecl](https://github.com/ankelkoss/ecl), [Matrix](https://github.com/ankelkoss/Matrix) | Оценка состояния и линейная алгебра |
| [GpsDrivers](https://github.com/ankelkoss/GpsDrivers) | Драйверы GPS |
| [jMAVSim](https://github.com/ankelkoss/jMAVSim), [sitl_gazebo](https://github.com/ankelkoss/sitl_gazebo), [PX4-FlightGear-Bridge](https://github.com/ankelkoss/PX4-FlightGear-Bridge) | Симуляторы |
| [cmake_hexagon](https://github.com/ankelkoss/cmake_hexagon), [dspal](https://github.com/ankelkoss/dspal) | Сборка под процессоры Qualcomm |
| [DSDL](https://github.com/ankelkoss/DSDL), [pydronecan](https://github.com/ankelkoss/pydronecan) | Описания сообщений и Python-инструменты внутри uavcan |
| [jMAVlib](https://github.com/ankelkoss/jMAVlib) | Библиотека MAVLink внутри jMAVSim |
| [OpticalFlow](https://github.com/ankelkoss/OpticalFlow), [klt_feature_tracker](https://github.com/ankelkoss/klt_feature_tracker) | Оптический поток внутри sitl_gazebo |
| [FlightGear-Rascal](https://github.com/ankelkoss/FlightGear-Rascal), [FlightGear-TF-G1](https://github.com/ankelkoss/FlightGear-TF-G1), [FlightGear-TF-R1](https://github.com/ankelkoss/FlightGear-TF-R1), [FlightGear-TF-G2](https://github.com/ankelkoss/FlightGear-TF-G2) | Модели аппаратов внутри PX4-FlightGear-Bridge |
