const Database = require('better-sqlite3');

function createConnection(dbPath = process.env.CONTACTS_DB_PATH || 'contacts.db') {
  return new Database(dbPath);
}

module.exports = { createConnection };
