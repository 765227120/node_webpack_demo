const sqlite3 = require('sqlite3').verbose();
const db = new sqlite3.Database('./test.db');

db.serialize(() => {
  db.run('CREATE TABLE IF NOT EXISTS demo (id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT)');
  db.run('INSERT INTO demo (name) VALUES (?)', ['测试数据']);
});

db.close();
