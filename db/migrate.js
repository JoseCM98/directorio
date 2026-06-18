const fs = require('fs');
const path = require('path');
const { createConnection } = require('./connection');

const migrationsDir = path.join(__dirname, 'migrations');

function migrate(db) {
  db.exec(`
    CREATE TABLE IF NOT EXISTS schema_migrations (
      name       TEXT PRIMARY KEY,
      applied_at TEXT NOT NULL DEFAULT (datetime('now'))
    )
  `);

  const applied = new Set(
    db.prepare('SELECT name FROM schema_migrations').all().map(row => row.name)
  );

  const migrations = fs.readdirSync(migrationsDir)
    .filter(file => file.endsWith('.sql'))
    .sort();

  const applyMigration = db.transaction((name, sql) => {
    db.exec(sql);
    db.prepare('INSERT INTO schema_migrations (name) VALUES (?)').run(name);
  });

  for (const name of migrations) {
    if (applied.has(name)) continue;

    const sql = fs.readFileSync(path.join(migrationsDir, name), 'utf8');
    applyMigration(name, sql);
  }
}

if (require.main === module) {
  const db = createConnection();
  migrate(db);
  db.close();
  console.log('Migraciones aplicadas.');
}

module.exports = { migrate };
