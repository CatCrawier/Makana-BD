-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Servidor: 127.0.0.1
-- Tiempo de generación: 12-03-2026 a las 21:08:01
-- Versión del servidor: 10.4.32-MariaDB
-- Versión de PHP: 8.2.12

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Base de datos: `makana_pizza`
--

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `categorias`
--

CREATE TABLE `categorias` (
  `categoria_id` int(11) NOT NULL,
  `nombre` varchar(100) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Volcado de datos para la tabla `categorias`
--

INSERT INTO `categorias` (`categoria_id`, `nombre`) VALUES
(1, 'Pizzas'),
(2, 'Hamburguesas'),
(3, 'Perros Calientes'),
(4, 'Perras'),
(5, 'Lasañas'),
(6, 'Mazorca Desgranada'),
(7, 'Costillas de Cerdo BBQ'),
(8, 'Costillas de Cerdo Esquifritas'),
(9, 'Churrasco'),
(10, 'Pechuga a la Plancha'),
(11, 'Sándwich'),
(12, 'Patacones'),
(13, 'Alitas'),
(14, 'Mixto de Alitas y Costillas'),
(15, 'Chuzo Desgranado'),
(16, 'Entradas'),
(17, 'Acompañantes y Extras'),
(18, 'Bebidas'),
(19, 'Jugos Naturales');

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `clientes`
--

CREATE TABLE `clientes` (
  `cliente_id` int(11) NOT NULL,
  `nombre` varchar(150) NOT NULL,
  `telefono` varchar(20) DEFAULT NULL,
  `direccion` text DEFAULT NULL,
  `fecha_registro` datetime DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Volcado de datos para la tabla `clientes`
--

INSERT INTO `clientes` (`cliente_id`, `nombre`, `telefono`, `direccion`, `fecha_registro`) VALUES
(1, 'Adrian', '3238141619', '', '2026-03-12 14:23:32'),
(2, 'Edwin', '1234567890', '', '2026-03-12 14:23:44');

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `detalle_pedidos`
--

CREATE TABLE `detalle_pedidos` (
  `detalle_id` int(11) NOT NULL,
  `pedido_id` int(11) NOT NULL,
  `producto_id` int(11) NOT NULL,
  `cantidad` int(11) NOT NULL DEFAULT 1,
  `precio_unitario` decimal(10,2) NOT NULL,
  `subtotal` decimal(10,2) GENERATED ALWAYS AS (`cantidad` * `precio_unitario`) STORED
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Volcado de datos para la tabla `detalle_pedidos`
--

INSERT INTO `detalle_pedidos` (`detalle_id`, `pedido_id`, `producto_id`, `cantidad`, `precio_unitario`) VALUES
(1, 1, 28, 1, 28000.00),
(2, 1, 29, 1, 26500.00),
(3, 2, 1, 1, 17000.00),
(4, 3, 28, 1, 28000.00),
(5, 3, 29, 1, 26500.00);

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `pedidos`
--

CREATE TABLE `pedidos` (
  `pedido_id` int(11) NOT NULL,
  `cliente_id` int(11) NOT NULL,
  `fecha` datetime DEFAULT current_timestamp(),
  `canal` enum('local','domicilio','whatsapp') NOT NULL,
  `estado` enum('pendiente','en_preparacion','listo','entregado','cancelado') DEFAULT 'pendiente',
  `total` decimal(10,2) DEFAULT 0.00,
  `notas` text DEFAULT NULL,
  `eliminado` tinyint(1) DEFAULT 0
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Volcado de datos para la tabla `pedidos`
--

INSERT INTO `pedidos` (`pedido_id`, `cliente_id`, `fecha`, `canal`, `estado`, `total`, `notas`, `eliminado`) VALUES
(1, 1, '2026-03-12 14:24:21', 'whatsapp', 'entregado', 54500.00, '', 1),
(2, 2, '2026-03-12 14:25:24', 'local', 'entregado', 17000.00, '', 1),
(3, 1, '2026-03-12 14:33:43', 'domicilio', 'cancelado', 54500.00, '', 1);

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `productos`
--

CREATE TABLE `productos` (
  `producto_id` int(11) NOT NULL,
  `categoria_id` int(11) NOT NULL,
  `nombre` varchar(150) NOT NULL,
  `descripcion` text DEFAULT NULL,
  `precio` decimal(10,2) NOT NULL,
  `precio_combo` decimal(10,2) DEFAULT NULL,
  `precio_grande` decimal(10,2) DEFAULT NULL,
  `disponible` tinyint(1) DEFAULT 1
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Volcado de datos para la tabla `productos`
--

INSERT INTO `productos` (`producto_id`, `categoria_id`, `nombre`, `descripcion`, `precio`, `precio_combo`, `precio_grande`, `disponible`) VALUES
(1, 1, 'Pizza Pequeña', NULL, 17000.00, NULL, NULL, 1),
(2, 1, 'Pizza Mini', NULL, 23000.00, NULL, NULL, 1),
(3, 1, 'Pizza Mediana', NULL, 25000.00, NULL, NULL, 1),
(4, 1, 'Pizza Grande (1)', NULL, 25000.00, NULL, NULL, 1),
(5, 1, 'Pizza Grande (2)', NULL, 30000.00, NULL, NULL, 1),
(6, 2, 'Hamburguesa Makaná', NULL, 17000.00, 27000.00, NULL, 1),
(7, 2, 'Hamburguesa Especial', NULL, 11000.00, 26000.00, NULL, 1),
(8, 2, 'Hamburguesa Doble de Pollo', NULL, 18000.00, 25000.00, NULL, 1),
(9, 2, 'Hamburguesa Callejera', NULL, 76000.00, 23500.00, NULL, 1),
(10, 2, 'Hamburguesa Doble de Pollo (2)', NULL, 17500.00, 23500.00, NULL, 1),
(11, 2, 'Hamburguesa Mixta', NULL, 27500.00, 23500.00, NULL, 1),
(12, 2, 'Hamburguesa Súper Makaná', NULL, 27500.00, 27500.00, NULL, 1),
(13, 2, 'Hamburguesa Criolla', NULL, 27500.00, 27000.00, NULL, 1),
(14, 2, 'Hamburguesa Paisa', NULL, 29000.00, 27500.00, NULL, 1),
(15, 2, 'Hamburguesa Texaná', NULL, 27500.00, 27500.00, NULL, 1),
(16, 2, 'Hamburguesa Ranchera', NULL, 21500.00, 27500.00, NULL, 1),
(17, 2, 'Hamburguesa Radcc', NULL, 40000.00, 28500.00, NULL, 1),
(18, 2, 'Hamburguesa Ranchera (2)', NULL, 23000.00, 21000.00, NULL, 1),
(19, 3, 'Perro Caliente Makaná', NULL, 17000.00, 22000.00, NULL, 1),
(20, 3, 'Perro Caliente Especial', NULL, 17000.00, 27500.00, NULL, 1),
(21, 3, 'Perro Caliente Americano', NULL, 18000.00, 27500.00, NULL, 1),
(22, 3, 'Perro Caliente Hawaiana', NULL, 17000.00, 23300.00, NULL, 1),
(23, 3, 'Perro Caliente Mexicana', NULL, 17000.00, 27500.00, NULL, 1),
(24, 3, 'Perro Caliente Paisa', NULL, 12000.00, 27500.00, NULL, 1),
(25, 3, 'Perro Caliente Paisa (2)', NULL, 26500.00, 25500.00, NULL, 1),
(26, 3, 'Choriperro', NULL, 27000.00, 29300.00, NULL, 1),
(27, 3, 'Choriperro (2)', NULL, 22500.00, 28500.00, NULL, 1),
(28, 4, 'Perra Makaná', NULL, 28000.00, NULL, NULL, 1),
(29, 4, 'Perra Especial', NULL, 26500.00, NULL, NULL, 1),
(30, 4, 'Perra Ranchera', NULL, 28500.00, NULL, NULL, 1),
(31, 5, 'Lasaña Pollo Champiñón', NULL, 23000.00, NULL, 23000.00, 1),
(32, 5, 'Lasaña Bolóñesa', NULL, 21000.00, NULL, 24000.00, 1),
(33, 5, 'Lasaña Mixta', NULL, 21000.00, NULL, 22000.00, 1),
(34, 5, 'Lasaña Vegetariana', NULL, 26000.00, NULL, 22000.00, 1),
(35, 6, 'Mazorca Makaná Grande', NULL, 43000.00, NULL, NULL, 1),
(36, 6, 'Mazorca Makaná Mini', NULL, 22500.00, NULL, NULL, 1),
(37, 6, 'Mazorcad Seatblo Grande', NULL, 25000.00, NULL, NULL, 1),
(38, 6, 'Mazorcad Seatblo Mini', NULL, 25000.00, NULL, NULL, 1),
(39, 6, 'Especial Corre Tochita Grande', NULL, 20000.00, NULL, NULL, 1),
(40, 6, 'Especial Corre Tochita Mini', NULL, 20000.00, NULL, NULL, 1),
(41, 7, 'Costillas de Cerdo BBQ Mini (230g)', NULL, 23000.00, NULL, NULL, 1),
(42, 7, 'Costillas de Cerdo BBQ Grande', NULL, 33000.00, NULL, NULL, 1),
(43, 8, 'Costillas Esquifritas Makaná Mini', NULL, 16000.00, NULL, NULL, 1),
(44, 8, 'Costillas Esquifritas Makaná Grande', NULL, 23000.00, NULL, NULL, 1),
(45, 8, 'Costillas Esquifritas Especial Mini', NULL, 16000.00, NULL, NULL, 1),
(46, 8, 'Costillas Esquifritas Especial Grande', NULL, 28000.00, NULL, NULL, 1),
(47, 9, 'Churrasco Pollo Champiñón', NULL, 22000.00, NULL, NULL, 1),
(48, 9, 'Churrasco Especial', NULL, 37000.00, NULL, NULL, 1),
(49, 10, 'Pechuga Begglers', NULL, 22000.00, NULL, NULL, 1),
(50, 10, 'Pechuga Sczena', NULL, 46000.00, NULL, NULL, 1),
(51, 11, 'Sándwich Makaná', NULL, 11000.00, 23000.00, NULL, 1),
(52, 11, 'Sándwich Pollo', NULL, 11500.00, 25500.00, NULL, 1),
(53, 11, 'Sándwich Mexicana', NULL, 23500.00, 29500.00, NULL, 1),
(54, 11, 'Sándwich Criolla', NULL, 10500.00, 25500.00, NULL, 1),
(55, 11, 'Sándwich Frio', NULL, 10000.00, 20500.00, NULL, 1),
(56, 12, 'Patacón Makaná', NULL, 33000.00, NULL, NULL, 1),
(57, 12, 'Patacón Especial', NULL, 28000.00, NULL, NULL, 1),
(58, 12, 'Patacón Mixta', NULL, 28000.00, NULL, NULL, 1),
(59, 12, 'Patacón Ranchero', NULL, 16000.00, NULL, NULL, 1),
(60, 13, 'Alitas Mini', NULL, 20000.00, NULL, NULL, 1),
(61, 13, 'Alitas Grande', NULL, 27000.00, NULL, NULL, 1),
(62, 14, 'Mixto Alitas y Costillas Mini', NULL, 20000.00, NULL, 70000.00, 1),
(63, 14, 'Mixto Alitas y Costillas Especial', NULL, 23000.00, NULL, 29000.00, 1),
(64, 15, 'Chuzo Desgranado Normal', NULL, 25000.00, NULL, NULL, 1),
(65, 15, 'Chuzo Desgranado De Rasolula', NULL, 34000.00, NULL, NULL, 1),
(66, 16, 'Chorizo BBQ', NULL, 10000.00, NULL, NULL, 1),
(67, 16, 'Platanitos con Hogao', NULL, 14000.00, NULL, NULL, 1),
(68, 16, 'Platanitos con Hogao y Queso', NULL, 18000.00, NULL, NULL, 1),
(69, 16, 'Porción de Chorizos', NULL, 9000.00, NULL, NULL, 1),
(70, 16, 'Porción Huevitos de Codorniz', NULL, 4000.00, NULL, NULL, 1),
(71, 17, 'Porción de Papa a la Francesa o Criolla', NULL, 7000.00, NULL, NULL, 1),
(72, 17, 'Porción de Yuca', NULL, 7000.00, NULL, NULL, 1),
(73, 17, 'Salchipapa', NULL, 7000.00, NULL, NULL, 1),
(74, 17, 'Salchipapa con Queso', NULL, 10500.00, NULL, NULL, 1),
(75, 17, 'Salchipapa con Huevitos', NULL, 11000.00, NULL, NULL, 1),
(76, 17, 'Salchipapa Mixto', NULL, 12000.00, NULL, NULL, 1),
(77, 17, 'Salchipapa Mixto con Queso', NULL, 12000.00, NULL, NULL, 1),
(78, 17, 'Salchipapa Mixto con Huevitos', NULL, 12000.00, NULL, NULL, 1),
(79, 17, 'Mazorcada Desgranada', NULL, 9000.00, NULL, NULL, 1),
(80, 17, 'Aros de Cebolla', NULL, 9000.00, NULL, NULL, 1),
(81, 17, 'Frutas en Casa Duo', NULL, 7000.00, NULL, NULL, 1),
(82, 17, 'Churroca Arequipe', NULL, 7000.00, NULL, NULL, 1),
(83, 17, 'Papa Chorreda', NULL, 5000.00, NULL, NULL, 1),
(84, 17, 'Papa Rellena', NULL, 5000.00, NULL, NULL, 1),
(85, 17, 'Empanada de Pollo', NULL, 2000.00, NULL, NULL, 1),
(86, 17, 'Arepa con Queso', NULL, 3500.00, NULL, NULL, 1),
(87, 17, 'Ensalada Extra', NULL, 3500.00, NULL, NULL, 1),
(88, 17, 'Porción de Queso', NULL, 5000.00, NULL, NULL, 1),
(89, 18, 'Gaseosa 3L', NULL, 12000.00, NULL, NULL, 1),
(90, 18, 'Gaseosa Coca Cola 1.5L', NULL, 12000.00, NULL, NULL, 1),
(91, 18, 'Gaseosa Postobón 1.5L', NULL, 17500.00, NULL, NULL, 1),
(92, 18, 'Pony Malta 1.5L', NULL, 18000.00, NULL, NULL, 1),
(93, 18, 'Gaseosa 350ml', NULL, 16000.00, NULL, NULL, 1),
(94, 18, 'Gaseosa 357ml', NULL, 16000.00, NULL, NULL, 1),
(95, 18, 'Gaseosa Mini PET', NULL, 16000.00, NULL, NULL, 1),
(96, 18, 'Botella de Agua', NULL, 29000.00, NULL, NULL, 1),
(97, 18, 'Águila Te', NULL, 12000.00, NULL, NULL, 1),
(98, 18, 'Tea', NULL, 25000.00, NULL, NULL, 1),
(99, 18, 'Corona', NULL, 25000.00, NULL, NULL, 1),
(100, 18, 'Club Colombia', NULL, 25000.00, NULL, NULL, 1),
(101, 18, 'Poker - Águila', NULL, 35000.00, NULL, NULL, 1),
(102, 19, 'Limonada Natural', NULL, 18000.00, NULL, NULL, 1),
(103, 19, 'Limonada Especial', NULL, 18000.00, NULL, NULL, 1),
(104, 19, 'Jugo Natural', NULL, 18000.00, NULL, NULL, 1),
(105, 19, 'Jarra Limonada Natural', NULL, 18000.00, NULL, NULL, 1);

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `promociones`
--

CREATE TABLE `promociones` (
  `promo_id` int(11) NOT NULL,
  `titulo` varchar(150) NOT NULL,
  `descripcion` text DEFAULT NULL,
  `activa` tinyint(1) DEFAULT 1,
  `fecha_inicio` date DEFAULT NULL,
  `fecha_fin` date DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Volcado de datos para la tabla `promociones`
--

INSERT INTO `promociones` (`promo_id`, `titulo`, `descripcion`, `activa`, `fecha_inicio`, `fecha_fin`) VALUES
(1, '2x1 en Pizzas', 'Todos los martes pide dos pizzas y paga solo una.', 1, '2026-01-01', NULL),
(2, 'Costillas BBQ', 'Porción mini (230g) desde $23.000 y grande desde $33.000.', 1, '2026-01-01', NULL),
(3, 'Domicilios', 'Makaná Principal: 210 267 8422 · 313 302 6612. Makaná Plus: 323 735 1470.', 1, '2026-01-01', NULL),
(4, 'Cumpleaños', 'Celebra con nosotros y recibe un postre gratis en tu día especial.', 1, '2026-01-01', NULL);

--
-- Índices para tablas volcadas
--

--
-- Indices de la tabla `categorias`
--
ALTER TABLE `categorias`
  ADD PRIMARY KEY (`categoria_id`);

--
-- Indices de la tabla `clientes`
--
ALTER TABLE `clientes`
  ADD PRIMARY KEY (`cliente_id`);

--
-- Indices de la tabla `detalle_pedidos`
--
ALTER TABLE `detalle_pedidos`
  ADD PRIMARY KEY (`detalle_id`),
  ADD KEY `pedido_id` (`pedido_id`),
  ADD KEY `producto_id` (`producto_id`);

--
-- Indices de la tabla `pedidos`
--
ALTER TABLE `pedidos`
  ADD PRIMARY KEY (`pedido_id`),
  ADD KEY `cliente_id` (`cliente_id`);

--
-- Indices de la tabla `productos`
--
ALTER TABLE `productos`
  ADD PRIMARY KEY (`producto_id`),
  ADD KEY `categoria_id` (`categoria_id`);

--
-- Indices de la tabla `promociones`
--
ALTER TABLE `promociones`
  ADD PRIMARY KEY (`promo_id`);

--
-- AUTO_INCREMENT de las tablas volcadas
--

--
-- AUTO_INCREMENT de la tabla `categorias`
--
ALTER TABLE `categorias`
  MODIFY `categoria_id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=20;

--
-- AUTO_INCREMENT de la tabla `clientes`
--
ALTER TABLE `clientes`
  MODIFY `cliente_id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=3;

--
-- AUTO_INCREMENT de la tabla `detalle_pedidos`
--
ALTER TABLE `detalle_pedidos`
  MODIFY `detalle_id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=6;

--
-- AUTO_INCREMENT de la tabla `pedidos`
--
ALTER TABLE `pedidos`
  MODIFY `pedido_id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=4;

--
-- AUTO_INCREMENT de la tabla `productos`
--
ALTER TABLE `productos`
  MODIFY `producto_id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=106;

--
-- AUTO_INCREMENT de la tabla `promociones`
--
ALTER TABLE `promociones`
  MODIFY `promo_id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=5;

--
-- Restricciones para tablas volcadas
--

--
-- Filtros para la tabla `detalle_pedidos`
--
ALTER TABLE `detalle_pedidos`
  ADD CONSTRAINT `detalle_pedidos_ibfk_1` FOREIGN KEY (`pedido_id`) REFERENCES `pedidos` (`pedido_id`),
  ADD CONSTRAINT `detalle_pedidos_ibfk_2` FOREIGN KEY (`producto_id`) REFERENCES `productos` (`producto_id`);

--
-- Filtros para la tabla `pedidos`
--
ALTER TABLE `pedidos`
  ADD CONSTRAINT `pedidos_ibfk_1` FOREIGN KEY (`cliente_id`) REFERENCES `clientes` (`cliente_id`);

--
-- Filtros para la tabla `productos`
--
ALTER TABLE `productos`
  ADD CONSTRAINT `productos_ibfk_1` FOREIGN KEY (`categoria_id`) REFERENCES `categorias` (`categoria_id`);
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
