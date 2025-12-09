-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Servidor: 127.0.0.1
-- Tiempo de generación: 09-12-2025 a las 05:52:21
-- Versión del servidor: 11.8.3-MariaDB
-- Versión de PHP: 8.0.30

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Base de datos: `misperris`
--

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `api_sugerencias`
--

CREATE TABLE `api_sugerencias` (
  `id` bigint(20) NOT NULL,
  `nombre_contacto` varchar(100) NOT NULL,
  `email_contacto` varchar(254) NOT NULL,
  `telefono_contacto` varchar(12) DEFAULT NULL,
  `tipo` varchar(20) NOT NULL,
  `asunto` varchar(200) NOT NULL,
  `mensaje` longtext NOT NULL,
  `fecha_creacion` datetime(6) NOT NULL,
  `fecha_actualizacion` datetime(6) NOT NULL,
  `estado` varchar(20) NOT NULL,
  `respuesta_admin` longtext DEFAULT NULL,
  `fecha_respuesta` datetime(6) DEFAULT NULL,
  `ip_address` char(39) DEFAULT NULL,
  `user_agent` varchar(255) DEFAULT NULL,
  `usuario_id` bigint(20) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_uca1400_ai_ci;

--
-- Volcado de datos para la tabla `api_sugerencias`
--

INSERT INTO `api_sugerencias` (`id`, `nombre_contacto`, `email_contacto`, `telefono_contacto`, `tipo`, `asunto`, `mensaje`, `fecha_creacion`, `fecha_actualizacion`, `estado`, `respuesta_admin`, `fecha_respuesta`, `ip_address`, `user_agent`, `usuario_id`) VALUES
(2, 'Lucas Pan', 'lucas.pan@correo.cl', '999-999-0000', 'FELICITACION', 'sugerencias', 'que buenas sugerencias han implementado', '2025-12-08 21:32:07.721750', '2025-12-08 21:32:07.721802', 'PENDIENTE', NULL, NULL, '127.0.0.1', 'python-requests/2.32.5', NULL),
(3, 'Lucas Pan', 'lucas.pan@correo.cl', '999-999-0000', 'QUEJA', 'nfvinrtbu', 'dvcerjivnruitbrbn', '2025-12-08 21:33:16.363854', '2025-12-09 03:02:52.452643', 'EN_REVISION', 'algun dia', NULL, '127.0.0.1', 'python-requests/2.32.5', NULL);

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `authtoken_token`
--

CREATE TABLE `authtoken_token` (
  `key` varchar(40) NOT NULL,
  `created` datetime(6) NOT NULL,
  `user_id` int(11) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_uca1400_ai_ci;

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `auth_group`
--

CREATE TABLE `auth_group` (
  `id` int(11) NOT NULL,
  `name` varchar(150) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_uca1400_ai_ci;

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `auth_group_permissions`
--

CREATE TABLE `auth_group_permissions` (
  `id` int(11) NOT NULL,
  `group_id` int(11) NOT NULL,
  `permission_id` int(11) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_uca1400_ai_ci;

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `auth_permission`
--

CREATE TABLE `auth_permission` (
  `id` int(11) NOT NULL,
  `name` varchar(255) NOT NULL,
  `content_type_id` int(11) NOT NULL,
  `codename` varchar(100) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_uca1400_ai_ci;

--
-- Volcado de datos para la tabla `auth_permission`
--

INSERT INTO `auth_permission` (`id`, `name`, `content_type_id`, `codename`) VALUES
(1, 'Can add log entry', 1, 'add_logentry'),
(2, 'Can change log entry', 1, 'change_logentry'),
(3, 'Can delete log entry', 1, 'delete_logentry'),
(4, 'Can view log entry', 1, 'view_logentry'),
(5, 'Can add permission', 2, 'add_permission'),
(6, 'Can change permission', 2, 'change_permission'),
(7, 'Can delete permission', 2, 'delete_permission'),
(8, 'Can view permission', 2, 'view_permission'),
(9, 'Can add group', 3, 'add_group'),
(10, 'Can change group', 3, 'change_group'),
(11, 'Can delete group', 3, 'delete_group'),
(12, 'Can view group', 3, 'view_group'),
(13, 'Can add user', 4, 'add_user'),
(14, 'Can change user', 4, 'change_user'),
(15, 'Can delete user', 4, 'delete_user'),
(16, 'Can view user', 4, 'view_user'),
(17, 'Can add content type', 5, 'add_contenttype'),
(18, 'Can change content type', 5, 'change_contenttype'),
(19, 'Can delete content type', 5, 'delete_contenttype'),
(20, 'Can view content type', 5, 'view_contenttype'),
(21, 'Can add session', 6, 'add_session'),
(22, 'Can change session', 6, 'change_session'),
(23, 'Can delete session', 6, 'delete_session'),
(24, 'Can view session', 6, 'view_session'),
(25, 'Can add Cliente', 7, 'add_cliente'),
(26, 'Can change Cliente', 7, 'change_cliente'),
(27, 'Can delete Cliente', 7, 'delete_cliente'),
(28, 'Can view Cliente', 7, 'view_cliente'),
(29, 'Can add Empleado', 8, 'add_empleado'),
(30, 'Can change Empleado', 8, 'change_empleado'),
(31, 'Can delete Empleado', 8, 'delete_empleado'),
(32, 'Can view Empleado', 8, 'view_empleado'),
(33, 'Can add Mascota', 9, 'add_mascota'),
(34, 'Can change Mascota', 9, 'change_mascota'),
(35, 'Can delete Mascota', 9, 'delete_mascota'),
(36, 'Can view Mascota', 9, 'view_mascota'),
(37, 'Can add Usuario', 10, 'add_usuario'),
(38, 'Can change Usuario', 10, 'change_usuario'),
(39, 'Can delete Usuario', 10, 'delete_usuario'),
(40, 'Can view Usuario', 10, 'view_usuario'),
(41, 'Can add Solicitud', 11, 'add_solicitud'),
(42, 'Can change Solicitud', 11, 'change_solicitud'),
(43, 'Can delete Solicitud', 11, 'delete_solicitud'),
(44, 'Can view Solicitud', 11, 'view_solicitud'),
(45, 'Can add Token', 12, 'add_token'),
(46, 'Can change Token', 12, 'change_token'),
(47, 'Can delete Token', 12, 'delete_token'),
(48, 'Can view Token', 12, 'view_token'),
(49, 'Can add Token', 13, 'add_tokenproxy'),
(50, 'Can change Token', 13, 'change_tokenproxy'),
(51, 'Can delete Token', 13, 'delete_tokenproxy'),
(52, 'Can view Token', 13, 'view_tokenproxy'),
(53, 'Can add Sugerencia', 14, 'add_sugerencia'),
(54, 'Can change Sugerencia', 14, 'change_sugerencia'),
(55, 'Can delete Sugerencia', 14, 'delete_sugerencia'),
(56, 'Can view Sugerencia', 14, 'view_sugerencia');

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `auth_user`
--

CREATE TABLE `auth_user` (
  `id` int(11) NOT NULL,
  `password` varchar(128) NOT NULL,
  `last_login` datetime(6) DEFAULT NULL,
  `is_superuser` tinyint(1) NOT NULL,
  `username` varchar(150) NOT NULL,
  `first_name` varchar(150) NOT NULL,
  `last_name` varchar(150) NOT NULL,
  `email` varchar(254) NOT NULL,
  `is_staff` tinyint(1) NOT NULL,
  `is_active` tinyint(1) NOT NULL,
  `date_joined` datetime(6) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_uca1400_ai_ci;

--
-- Volcado de datos para la tabla `auth_user`
--

INSERT INTO `auth_user` (`id`, `password`, `last_login`, `is_superuser`, `username`, `first_name`, `last_name`, `email`, `is_staff`, `is_active`, `date_joined`) VALUES
(1, 'pbkdf2_sha256$1000000$ZvO1t74rP8aN2PHOweCUJo$jav9tqeCnctrovq8iWQsgk7yJ3x/KuUakgiKLblqBuQ=', '2025-11-03 20:45:15.919693', 1, 'misperrus', '', '', 'misperrus@correo.cl', 1, 1, '2025-11-03 20:45:05.391830'),
(2, 'pbkdf2_sha256$1000000$EUWPjUbEz2L3wccEUwWRSG$sI+452wNSmtrwwx/DeD66x6A3M8Y2r2yGYO0/0GUXJ4=', '2025-12-08 02:51:28.514781', 1, 'misperros', '', '', 'misperros@correo.com', 1, 1, '2025-12-08 02:50:28.399323');

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `auth_user_groups`
--

CREATE TABLE `auth_user_groups` (
  `id` int(11) NOT NULL,
  `user_id` int(11) NOT NULL,
  `group_id` int(11) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_uca1400_ai_ci;

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `auth_user_user_permissions`
--

CREATE TABLE `auth_user_user_permissions` (
  `id` int(11) NOT NULL,
  `user_id` int(11) NOT NULL,
  `permission_id` int(11) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_uca1400_ai_ci;

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `django_admin_log`
--

CREATE TABLE `django_admin_log` (
  `id` int(11) NOT NULL,
  `action_time` datetime(6) NOT NULL,
  `object_id` longtext DEFAULT NULL,
  `object_repr` varchar(200) NOT NULL,
  `action_flag` smallint(5) UNSIGNED NOT NULL CHECK (`action_flag` >= 0),
  `change_message` longtext NOT NULL,
  `content_type_id` int(11) DEFAULT NULL,
  `user_id` int(11) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_uca1400_ai_ci;

--
-- Volcado de datos para la tabla `django_admin_log`
--

INSERT INTO `django_admin_log` (`id`, `action_time`, `object_id`, `object_repr`, `action_flag`, `change_message`, `content_type_id`, `user_id`) VALUES
(1, '2025-11-03 20:45:43.640128', '1', 'admin', 1, '[{\"added\": {}}]', 10, 1),
(2, '2025-11-03 20:46:16.907783', '1', 'Carlos', 1, '[{\"added\": {}}]', 8, 1);

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `django_content_type`
--

CREATE TABLE `django_content_type` (
  `id` int(11) NOT NULL,
  `app_label` varchar(100) NOT NULL,
  `model` varchar(100) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_uca1400_ai_ci;

--
-- Volcado de datos para la tabla `django_content_type`
--

INSERT INTO `django_content_type` (`id`, `app_label`, `model`) VALUES
(1, 'admin', 'logentry'),
(14, 'api_misperris_app', 'sugerencia'),
(3, 'auth', 'group'),
(2, 'auth', 'permission'),
(4, 'auth', 'user'),
(12, 'authtoken', 'token'),
(13, 'authtoken', 'tokenproxy'),
(5, 'contenttypes', 'contenttype'),
(7, 'mascotas', 'cliente'),
(8, 'mascotas', 'empleado'),
(9, 'mascotas', 'mascota'),
(11, 'mascotas', 'solicitud'),
(10, 'mascotas', 'usuario'),
(6, 'sessions', 'session');

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `django_migrations`
--

CREATE TABLE `django_migrations` (
  `id` int(11) NOT NULL,
  `app` varchar(255) NOT NULL,
  `name` varchar(255) NOT NULL,
  `applied` datetime(6) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_uca1400_ai_ci;

--
-- Volcado de datos para la tabla `django_migrations`
--

INSERT INTO `django_migrations` (`id`, `app`, `name`, `applied`) VALUES
(1, 'contenttypes', '0001_initial', '2025-11-03 20:43:05.640826'),
(2, 'auth', '0001_initial', '2025-11-03 20:43:05.976468'),
(3, 'admin', '0001_initial', '2025-11-03 20:43:06.066256'),
(4, 'admin', '0002_logentry_remove_auto_add', '2025-11-03 20:43:06.078911'),
(5, 'admin', '0003_logentry_add_action_flag_choices', '2025-11-03 20:43:06.102998'),
(6, 'contenttypes', '0002_remove_content_type_name', '2025-11-03 20:43:06.183480'),
(7, 'auth', '0002_alter_permission_name_max_length', '2025-11-03 20:43:06.237673'),
(8, 'auth', '0003_alter_user_email_max_length', '2025-11-03 20:43:06.267408'),
(9, 'auth', '0004_alter_user_username_opts', '2025-11-03 20:43:06.281799'),
(10, 'auth', '0005_alter_user_last_login_null', '2025-11-03 20:43:06.320371'),
(11, 'auth', '0006_require_contenttypes_0002', '2025-11-03 20:43:06.323308'),
(12, 'auth', '0007_alter_validators_add_error_messages', '2025-11-03 20:43:06.337308'),
(13, 'auth', '0008_alter_user_username_max_length', '2025-11-03 20:43:06.374607'),
(14, 'auth', '0009_alter_user_last_name_max_length', '2025-11-03 20:43:06.410696'),
(15, 'auth', '0010_alter_group_name_max_length', '2025-11-03 20:43:06.442817'),
(16, 'auth', '0011_update_proxy_permissions', '2025-11-03 20:43:06.461218'),
(17, 'auth', '0012_alter_user_first_name_max_length', '2025-11-03 20:43:06.492348'),
(18, 'mascotas', '0001_initial', '2025-11-03 20:43:06.625992'),
(19, 'mascotas', '0002_cliente_estado_empleado_estado_mascota_estado_and_more', '2025-11-03 20:43:06.797234'),
(20, 'sessions', '0001_initial', '2025-11-03 20:43:06.834863'),
(21, 'api_misperris_app', '0001_initial', '2025-12-08 02:48:24.702738'),
(22, 'authtoken', '0001_initial', '2025-12-08 02:48:24.781637'),
(23, 'authtoken', '0002_auto_20160226_1747', '2025-12-08 02:48:24.836127'),
(24, 'authtoken', '0003_tokenproxy', '2025-12-08 02:48:24.840126'),
(25, 'authtoken', '0004_alter_tokenproxy_options', '2025-12-08 02:48:24.848203');

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `django_session`
--

CREATE TABLE `django_session` (
  `session_key` varchar(40) NOT NULL,
  `session_data` longtext NOT NULL,
  `expire_date` datetime(6) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_uca1400_ai_ci;

--
-- Volcado de datos para la tabla `django_session`
--

INSERT INTO `django_session` (`session_key`, `session_data`, `expire_date`) VALUES
('19en5j2jg0u4xm96d0buufhhrlnvgdxu', 'eyJlc19lbXBsZWFkbyI6dHJ1ZSwidXN1YXJpb19pZCI6MSwidXNlcm5hbWUiOiJhZG1pbiJ9:1vSpF7:_9C9D5NeRjtKhBHVMPotWurndXR6s9UXDKOPdMMcWJM', '2025-12-23 04:22:29.000392'),
('zxewn9vwsc67evi9mdrweugndgiaxcy5', '.eJxVTssSgiAU_RfWjpOEgC7b9w3O5XJJSqEBWTX9e9K4qOV5nxeboGzzVDKlyVs2so41v5wBfFCogr1DuMUWY9iSN221tIea22u0tFwO71_BDHmuaenOEqHj6oQ0dIPVAhzHQTkhOUepQEmptFJK92YwErUWiGLn8ex4T3sp5YnW50JgIxu3VKhhJRdIPn6fdxVSCrDSvgd29YG9P06wSew:1vG1lL:iOBtuXK66MyNtsV13z_TWHJBY9SZFAk-8UNEj-BaIE8', '2025-11-17 21:06:51.951214');

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `mascotas_cliente`
--

CREATE TABLE `mascotas_cliente` (
  `id` bigint(20) NOT NULL,
  `run` varchar(10) NOT NULL,
  `nombre_cleinte` varchar(100) NOT NULL,
  `apellido` varchar(100) NOT NULL,
  `correo` longtext NOT NULL,
  `telefono` varchar(12) NOT NULL,
  `estado` varchar(100) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_uca1400_ai_ci;

--
-- Volcado de datos para la tabla `mascotas_cliente`
--

INSERT INTO `mascotas_cliente` (`id`, `run`, `nombre_cleinte`, `apellido`, `correo`, `telefono`, `estado`) VALUES
(1, '21754632-2', 'Antonio', 'Sandia', 'antonio.sandia@correo.cl', '999-999-0000', 'ACT'),
(2, '12345678-9', 'Antonio', 'Sandia', 'antonio.sandia@correo.cl', '999-999-0000', 'ACT'),
(3, '87654321-9', 'Lucas', 'Pan', 'lucas.pan@correo.cl', '999-999-0000', 'ACT'),
(4, '21809241-0', 'Lucas', 'Pan', 'lucas.pan@correo.cl', '999-999-0000', 'ACT');

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `mascotas_empleado`
--

CREATE TABLE `mascotas_empleado` (
  `id` bigint(20) NOT NULL,
  `run` varchar(10) NOT NULL,
  `nombre_empleado` varchar(100) NOT NULL,
  `apellido_empledo` varchar(100) NOT NULL,
  `correo` longtext NOT NULL,
  `telefono` varchar(12) NOT NULL,
  `ocupacion` varchar(50) NOT NULL,
  `estado` varchar(100) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_uca1400_ai_ci;

--
-- Volcado de datos para la tabla `mascotas_empleado`
--

INSERT INTO `mascotas_empleado` (`id`, `run`, `nombre_empleado`, `apellido_empledo`, `correo`, `telefono`, `ocupacion`, `estado`) VALUES
(1, '12345678-9', 'Carlos', 'Wakawaka', 'c.wakawaka@correo.,cl', '999-999-0000', 'administrador', 'ACT');

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `mascotas_mascota`
--

CREATE TABLE `mascotas_mascota` (
  `id` bigint(20) NOT NULL,
  `nombre` varchar(100) NOT NULL,
  `raza` varchar(100) NOT NULL,
  `descripcion` longtext NOT NULL,
  `foto` varchar(100) DEFAULT NULL,
  `estado` varchar(100) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_uca1400_ai_ci;

--
-- Volcado de datos para la tabla `mascotas_mascota`
--

INSERT INTO `mascotas_mascota` (`id`, `nombre`, `raza`, `descripcion`, `foto`, `estado`) VALUES
(1, 'Manu', 'Galgo', 'grande', 'mascotas/galgo-italiano_qPDKE6c_olaom4r.jpg', 'ACT'),
(2, 'Sauron', 'Chihuahua', 'muerte', 'mascotas/chihuahua_W1E2Sgi.jpg', 'ACT');

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `mascotas_solicitud`
--

CREATE TABLE `mascotas_solicitud` (
  `id` bigint(20) NOT NULL,
  `detalle` longtext NOT NULL,
  `fecha` datetime(6) NOT NULL,
  `name_cliente_id` bigint(20) NOT NULL,
  `nombre_mascota_id` bigint(20) NOT NULL,
  `estado` varchar(100) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_uca1400_ai_ci;

--
-- Volcado de datos para la tabla `mascotas_solicitud`
--

INSERT INTO `mascotas_solicitud` (`id`, `detalle`, `fecha`, `name_cliente_id`, `nombre_mascota_id`, `estado`) VALUES
(1, 'me gusca comer', '2025-12-08 03:03:29.860683', 2, 2, 'ACT'),
(2, 'pollor cjefvr', '2025-12-08 03:18:31.460285', 2, 2, 'ACT'),
(3, 'carlos pinto me reclama', '2025-12-08 21:32:05.568205', 3, 1, 'ACT'),
(4, 'nvirnvbirbu', '2025-12-08 21:33:14.297946', 4, 1, 'ACT');

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `mascotas_usuario`
--

CREATE TABLE `mascotas_usuario` (
  `id` bigint(20) NOT NULL,
  `nombre_usuario` varchar(100) NOT NULL,
  `password` varchar(128) NOT NULL,
  `run_usuario` varchar(12) NOT NULL,
  `estado` varchar(100) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_uca1400_ai_ci;

--
-- Volcado de datos para la tabla `mascotas_usuario`
--

INSERT INTO `mascotas_usuario` (`id`, `nombre_usuario`, `password`, `run_usuario`, `estado`) VALUES
(1, 'admin', 'pollo1234', '12345678-9', 'ACT');

--
-- Índices para tablas volcadas
--

--
-- Indices de la tabla `api_sugerencias`
--
ALTER TABLE `api_sugerencias`
  ADD PRIMARY KEY (`id`),
  ADD KEY `api_sugerencias_usuario_id_5399e843_fk_mascotas_usuario_id` (`usuario_id`);

--
-- Indices de la tabla `authtoken_token`
--
ALTER TABLE `authtoken_token`
  ADD PRIMARY KEY (`key`),
  ADD UNIQUE KEY `user_id` (`user_id`);

--
-- Indices de la tabla `auth_group`
--
ALTER TABLE `auth_group`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `name` (`name`);

--
-- Indices de la tabla `auth_group_permissions`
--
ALTER TABLE `auth_group_permissions`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `auth_group_permissions_group_id_permission_id_0cd325b0_uniq` (`group_id`,`permission_id`),
  ADD KEY `auth_group_permissio_permission_id_84c5c92e_fk_auth_perm` (`permission_id`);

--
-- Indices de la tabla `auth_permission`
--
ALTER TABLE `auth_permission`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `auth_permission_content_type_id_codename_01ab375a_uniq` (`content_type_id`,`codename`);

--
-- Indices de la tabla `auth_user`
--
ALTER TABLE `auth_user`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `username` (`username`);

--
-- Indices de la tabla `auth_user_groups`
--
ALTER TABLE `auth_user_groups`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `auth_user_groups_user_id_group_id_94350c0c_uniq` (`user_id`,`group_id`),
  ADD KEY `auth_user_groups_group_id_97559544_fk_auth_group_id` (`group_id`);

--
-- Indices de la tabla `auth_user_user_permissions`
--
ALTER TABLE `auth_user_user_permissions`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `auth_user_user_permissions_user_id_permission_id_14a6b632_uniq` (`user_id`,`permission_id`),
  ADD KEY `auth_user_user_permi_permission_id_1fbb5f2c_fk_auth_perm` (`permission_id`);

--
-- Indices de la tabla `django_admin_log`
--
ALTER TABLE `django_admin_log`
  ADD PRIMARY KEY (`id`),
  ADD KEY `django_admin_log_content_type_id_c4bce8eb_fk_django_co` (`content_type_id`),
  ADD KEY `django_admin_log_user_id_c564eba6_fk_auth_user_id` (`user_id`);

--
-- Indices de la tabla `django_content_type`
--
ALTER TABLE `django_content_type`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `django_content_type_app_label_model_76bd3d3b_uniq` (`app_label`,`model`);

--
-- Indices de la tabla `django_migrations`
--
ALTER TABLE `django_migrations`
  ADD PRIMARY KEY (`id`);

--
-- Indices de la tabla `django_session`
--
ALTER TABLE `django_session`
  ADD PRIMARY KEY (`session_key`),
  ADD KEY `django_session_expire_date_a5c62663` (`expire_date`);

--
-- Indices de la tabla `mascotas_cliente`
--
ALTER TABLE `mascotas_cliente`
  ADD PRIMARY KEY (`id`);

--
-- Indices de la tabla `mascotas_empleado`
--
ALTER TABLE `mascotas_empleado`
  ADD PRIMARY KEY (`id`);

--
-- Indices de la tabla `mascotas_mascota`
--
ALTER TABLE `mascotas_mascota`
  ADD PRIMARY KEY (`id`);

--
-- Indices de la tabla `mascotas_solicitud`
--
ALTER TABLE `mascotas_solicitud`
  ADD PRIMARY KEY (`id`),
  ADD KEY `mascotas_solicitud_name_cliente_id_2dd00ec9_fk_mascotas_` (`name_cliente_id`),
  ADD KEY `mascotas_solicitud_nombre_mascota_id_5e5f297e_fk_mascotas_` (`nombre_mascota_id`);

--
-- Indices de la tabla `mascotas_usuario`
--
ALTER TABLE `mascotas_usuario`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `run_usuario` (`run_usuario`);

--
-- AUTO_INCREMENT de las tablas volcadas
--

--
-- AUTO_INCREMENT de la tabla `api_sugerencias`
--
ALTER TABLE `api_sugerencias`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=4;

--
-- AUTO_INCREMENT de la tabla `auth_group`
--
ALTER TABLE `auth_group`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT de la tabla `auth_group_permissions`
--
ALTER TABLE `auth_group_permissions`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT de la tabla `auth_permission`
--
ALTER TABLE `auth_permission`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=57;

--
-- AUTO_INCREMENT de la tabla `auth_user`
--
ALTER TABLE `auth_user`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=3;

--
-- AUTO_INCREMENT de la tabla `auth_user_groups`
--
ALTER TABLE `auth_user_groups`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT de la tabla `auth_user_user_permissions`
--
ALTER TABLE `auth_user_user_permissions`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT de la tabla `django_admin_log`
--
ALTER TABLE `django_admin_log`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=3;

--
-- AUTO_INCREMENT de la tabla `django_content_type`
--
ALTER TABLE `django_content_type`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=15;

--
-- AUTO_INCREMENT de la tabla `django_migrations`
--
ALTER TABLE `django_migrations`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=26;

--
-- AUTO_INCREMENT de la tabla `mascotas_cliente`
--
ALTER TABLE `mascotas_cliente`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=5;

--
-- AUTO_INCREMENT de la tabla `mascotas_empleado`
--
ALTER TABLE `mascotas_empleado`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=2;

--
-- AUTO_INCREMENT de la tabla `mascotas_mascota`
--
ALTER TABLE `mascotas_mascota`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=3;

--
-- AUTO_INCREMENT de la tabla `mascotas_solicitud`
--
ALTER TABLE `mascotas_solicitud`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=5;

--
-- AUTO_INCREMENT de la tabla `mascotas_usuario`
--
ALTER TABLE `mascotas_usuario`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=2;

--
-- Restricciones para tablas volcadas
--

--
-- Filtros para la tabla `api_sugerencias`
--
ALTER TABLE `api_sugerencias`
  ADD CONSTRAINT `api_sugerencias_usuario_id_5399e843_fk_mascotas_usuario_id` FOREIGN KEY (`usuario_id`) REFERENCES `mascotas_usuario` (`id`);

--
-- Filtros para la tabla `authtoken_token`
--
ALTER TABLE `authtoken_token`
  ADD CONSTRAINT `authtoken_token_user_id_35299eff_fk_auth_user_id` FOREIGN KEY (`user_id`) REFERENCES `auth_user` (`id`);

--
-- Filtros para la tabla `auth_group_permissions`
--
ALTER TABLE `auth_group_permissions`
  ADD CONSTRAINT `auth_group_permissio_permission_id_84c5c92e_fk_auth_perm` FOREIGN KEY (`permission_id`) REFERENCES `auth_permission` (`id`),
  ADD CONSTRAINT `auth_group_permissions_group_id_b120cbf9_fk_auth_group_id` FOREIGN KEY (`group_id`) REFERENCES `auth_group` (`id`);

--
-- Filtros para la tabla `auth_permission`
--
ALTER TABLE `auth_permission`
  ADD CONSTRAINT `auth_permission_content_type_id_2f476e4b_fk_django_co` FOREIGN KEY (`content_type_id`) REFERENCES `django_content_type` (`id`);

--
-- Filtros para la tabla `auth_user_groups`
--
ALTER TABLE `auth_user_groups`
  ADD CONSTRAINT `auth_user_groups_group_id_97559544_fk_auth_group_id` FOREIGN KEY (`group_id`) REFERENCES `auth_group` (`id`),
  ADD CONSTRAINT `auth_user_groups_user_id_6a12ed8b_fk_auth_user_id` FOREIGN KEY (`user_id`) REFERENCES `auth_user` (`id`);

--
-- Filtros para la tabla `auth_user_user_permissions`
--
ALTER TABLE `auth_user_user_permissions`
  ADD CONSTRAINT `auth_user_user_permi_permission_id_1fbb5f2c_fk_auth_perm` FOREIGN KEY (`permission_id`) REFERENCES `auth_permission` (`id`),
  ADD CONSTRAINT `auth_user_user_permissions_user_id_a95ead1b_fk_auth_user_id` FOREIGN KEY (`user_id`) REFERENCES `auth_user` (`id`);

--
-- Filtros para la tabla `django_admin_log`
--
ALTER TABLE `django_admin_log`
  ADD CONSTRAINT `django_admin_log_content_type_id_c4bce8eb_fk_django_co` FOREIGN KEY (`content_type_id`) REFERENCES `django_content_type` (`id`),
  ADD CONSTRAINT `django_admin_log_user_id_c564eba6_fk_auth_user_id` FOREIGN KEY (`user_id`) REFERENCES `auth_user` (`id`);

--
-- Filtros para la tabla `mascotas_solicitud`
--
ALTER TABLE `mascotas_solicitud`
  ADD CONSTRAINT `mascotas_solicitud_name_cliente_id_2dd00ec9_fk_mascotas_` FOREIGN KEY (`name_cliente_id`) REFERENCES `mascotas_cliente` (`id`),
  ADD CONSTRAINT `mascotas_solicitud_nombre_mascota_id_5e5f297e_fk_mascotas_` FOREIGN KEY (`nombre_mascota_id`) REFERENCES `mascotas_mascota` (`id`);
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
