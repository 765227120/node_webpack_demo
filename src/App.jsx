import React, { useEffect, useState } from 'react';
import 'antd/dist/reset.css';
import './App.less';

const apiBase = 'http://localhost:9998/api/demo';

export default function App() {
  const [list, setList] = useState([]);
  const [name, setName] = useState('');
  const [editId, setEditId] = useState(null);
  const [editName, setEditName] = useState('');

  //test1
  const loadList = () => {
    fetch(apiBase)
      .then(res => res.json())
      .then(res => setList(res.data || []));
  };

  useEffect(() => {
    loadList();
  }, []);

  const handleAdd = e => {
    e.preventDefault();
    if (!name) return;
    fetch(apiBase, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ name })
    }).then(() => {
      setName('');
      loadList();
    });
  };

  const handleDelete = id => {
    fetch(`${apiBase}/${id}`, { method: 'DELETE' })
      .then(() => loadList());
  };

  const handleEdit = (id, oldName) => {
    setEditId(id);
    setEditName(oldName);
  };

  const handleEditSubmit = (e, id, oldName) => {
    e.preventDefault();
    if (editName === oldName) {
      setEditId(null);
      setEditName('');
      return;
    }
    fetch(`${apiBase}/${id}`, {
      method: 'PUT',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ name: editName })
    }).then(() => {
      setEditId(null);
      setEditName('');
      loadList();
    });
  };

  return (
    <div className="app-container">
      <h2>Demo 表管理</h2>
      <form className="add-form" onSubmit={handleAdd}>
        <input value={name} onChange={e => setName(e.target.value)} placeholder="新名称" required />
        <button type="submit">新增</button>
      </form>
      <ul className="demo-list">
        {list.map(row => (
          <li key={row.id}>
            {editId === row.id ? (
              <form className="edit-form" onSubmit={e => handleEditSubmit(e, row.id, row.name)}>
                <input value={editName} onChange={e => setEditName(e.target.value)} required />
                <button type="submit" disabled={editName === row.name}>保存</button>
                <button type="button" onClick={() => setEditId(null)}>取消</button>
              </form>
            ) : (
              <>
                <span>id: {row.id}, name: {row.name}</span>
                <button onClick={() => handleEdit(row.id, row.name)}>编辑</button>
                <button onClick={() => handleDelete(row.id)}>删除</button>
              </>
            )}
          </li>
        ))}
      </ul>
    </div>
  );
}
