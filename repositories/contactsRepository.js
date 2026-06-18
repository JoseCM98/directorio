function createContactsRepository(db) {
  return {
    listContacts() {
      return db.prepare('SELECT * FROM contacts ORDER BY name').all();
    },

    findContactById(id) {
      return db.prepare('SELECT * FROM contacts WHERE id = ?').get(id);
    },

    createContact({ name, phone, email }) {
      const result = db.prepare(`
        INSERT INTO contacts (name, phone, email)
        VALUES (?, ?, ?)
      `).run(name, phone || null, email || null);

      return result.lastInsertRowid;
    },

    updateContact(id, { name, phone, email }) {
      return db.prepare(`
        UPDATE contacts
        SET name = ?, phone = ?, email = ?
        WHERE id = ?
      `).run(name, phone || null, email || null, id);
    },
  };
}

module.exports = createContactsRepository;
