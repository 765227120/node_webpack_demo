const express = require('express');
const app = express();
const port = 9998;

// 此处是后端服务
// 允许跨域
app.use((req, res, next) => {
  res.header('Access-Control-Allow-Origin', '*');
  res.header('Access-Control-Allow-Headers', 'Origin, X-Requested-With, Content-Type, Accept');
  res.header('Access-Control-Allow-Methods', 'GET,POST,PUT,DELETE,OPTIONS');
  res.header('Access-Control-Max-Age', '86400');
  if (req.method === 'OPTIONS') {
    return res.status(204).end();
  }
  next();
});

const sqlite3 = require('sqlite3').verbose();
app.use(express.json());

// 查询所有
app.get('/api/demo', (req, res) => {
  const db = new sqlite3.Database('./test.db');
  db.all('SELECT * FROM demo', (err, rows) => {
    db.close();
    if (err) {
      res.status(500).json({ error: err.message });
    } else {
      res.json({ data: rows });
    }
  });
});

// 新增
app.post('/api/demo', (req, res) => {
  const { name } = req.body;
  if (!name) return res.status(400).json({ error: 'name is required' });
  const db = new sqlite3.Database('./test.db');
  db.run('INSERT INTO demo (name) VALUES (?)', [name], function(err) {
    db.close();
    if (err) {
      res.status(500).json({ error: err.message });
    } else {
      res.json({ id: this.lastID, name });
    }
  });
});

// 删除
app.delete('/api/demo/:id', (req, res) => {
  const db = new sqlite3.Database('./test.db');
  db.run('DELETE FROM demo WHERE id = ?', [req.params.id], function(err) {
    db.close();
    if (err) {
      res.status(500).json({ error: err.message });
    } else {
      res.json({ success: true });
    }
  });
});

// 修改
app.put('/api/demo/:id', (req, res) => {
  console.log(req.body);
  const { name } = req.body;
  if (!name) return res.status(400).json({ error: 'name is required' });
  const db = new sqlite3.Database('./test.db');
  db.run('UPDATE demo SET name = ? WHERE id = ?', [name, req.params.id], function(err) {
    db.close();
    if (err) {
      res.status(500).json({ error: err.message });
    } else {
      res.json({ success: true });
    }
  });
});

app.listen(port, () => {
  console.log(`Backend API server running at http://localhost:${port}`);
});
