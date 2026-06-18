# Repository Guidelines

## Estructura del Proyecto y Organización

Este repositorio contiene un directorio de contactos pequeño hecho con Node.js, Express, Handlebars y SQLite.

- `server.js`: punto de entrada que inicia el servidor.
- `app.js`: factory de la aplicación Express, configuración de middleware, Handlebars y rutas.
- `db/`: conexión SQLite, migraciones y archivos SQL versionados.
- `routes/`: definición de rutas HTTP.
- `controllers/`: coordinación entre HTTP, repositorios y vistas.
- `repositories/`: consultas SQL parametrizadas.
- `views/`: plantillas Handlebars y layouts.
- `test/`: pruebas HTTP con `node:test` y `supertest`.
- `contacts.db`: archivo local de SQLite usado durante el desarrollo; no debe versionarse.
- `package.json` y `package-lock.json`: metadatos npm y versiones fijadas de dependencias.
- `node_modules/`: dependencias instaladas; no edites ni confirmes su contenido generado.

No hay frontend separado ni carpeta de assets todavía.

## Comandos de Desarrollo y Pruebas

- `npm install`: instala dependencias desde `package-lock.json`.
- `npm start`: inicia la aplicación localmente en `http://localhost:3000`.
- `npm run migrate`: aplica migraciones pendientes manualmente.
- `npm run seed`: inserta contactos de ejemplo en la base local.
- `npm test`: ejecuta pruebas HTTP con una base temporal.

No se requiere paso de build porque la app corre directamente en Node.js con módulos CommonJS.

## Estilo de Código y Convenciones

Usa CommonJS (`require`, `module.exports`) para mantener consistencia con el código existente. Mantén la separación por capas: rutas en `routes/`, controladores en `controllers/`, SQL en `repositories/` y HTML en `views/`.

Usa indentación de 2 espacios en JavaScript, punto y coma, y nombres descriptivos en camelCase para variables y funciones. Los nombres de tablas y columnas SQL deben mantenerse en minúsculas, siguiendo el esquema actual: `contacts`, `name`, `phone` y `email`.

Al renderizar HTML con Handlebars, evita triple-stash para valores ingresados por usuarios.

## Guía de Pruebas

Nombra los archivos de prueba según el comportamiento que cubren, por ejemplo `test/contacts.test.js`. Cubre los flujos de creación, listado, detalle y edición antes de cambiar rutas o el esquema de base de datos. Las pruebas deben usar una base temporal, no `contacts.db`.

## Commits y Pull Requests

Este repositorio todavía no tiene historial de commits, así que no existe una convención establecida. Usa mensajes cortos e imperativos, como `Agregar formulario de edición` o `Validar email de contacto`.

Los pull requests deben incluir una descripción concisa, pasos usados para verificar el cambio y capturas o ejemplos HTML para cambios visibles. Menciona cualquier cambio de esquema y si los archivos `contacts.db` existentes requieren migración o recreación.

## Seguridad y Configuración

La app guarda datos en un archivo SQLite local. No confirmes datos personales reales de contactos ni `contacts.db`. Mantén las consultas SQL parametrizadas con placeholders, como ya hace el código, y evita interpolar strings en sentencias SQL.
