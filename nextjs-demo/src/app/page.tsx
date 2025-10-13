'use client';

import { useState, useEffect } from 'react';

interface DemoItem {
  id: number;
  name: string;
}

export default function Home() {
  const [items, setItems] = useState<DemoItem[]>([]);
  const [newName, setNewName] = useState('');
  const [editingId, setEditingId] = useState<number | null>(null);
  const [editingName, setEditingName] = useState('');
  const [loading, setLoading] = useState(false);

  // 获取所有数据
  const fetchItems = async () => {
    try {
      setLoading(true);
      const response = await fetch('/api/demo');
      const result = await response.json();
      setItems(result.data || []);
    } catch (error) {
      console.error('获取数据失败:', error);
    } finally {
      setLoading(false);
    }
  };

  // 添加新项目
  const addItem = async () => {
    if (!newName.trim()) return;
    
    try {
      const response = await fetch('/api/demo', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ name: newName }),
      });
      
      if (response.ok) {
        setNewName('');
        fetchItems();
      }
    } catch (error) {
      console.error('添加失败:', error);
    }
  };

  // 删除项目
  const deleteItem = async (id: number) => {
    try {
      const response = await fetch(`/api/demo/${id}`, {
        method: 'DELETE',
      });
      
      if (response.ok) {
        fetchItems();
      }
    } catch (error) {
      console.error('删除失败:', error);
    }
  };

  // 更新项目
  const updateItem = async (id: number) => {
    if (!editingName.trim()) return;
    
    try {
      const response = await fetch(`/api/demo/${id}`, {
        method: 'PUT',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ name: editingName }),
      });
      
      if (response.ok) {
        setEditingId(null);
        setEditingName('');
        fetchItems();
      }
    } catch (error) {
      console.error('更新失败:', error);
    }
  };

  // 开始编辑
  const startEdit = (item: DemoItem) => {
    setEditingId(item.id);
    setEditingName(item.name);
  };

  // 取消编辑
  const cancelEdit = () => {
    setEditingId(null);
    setEditingName('');
  };

  useEffect(() => {
    fetchItems();
  }, []);

  return (
    <div className="min-h-screen bg-gray-50 py-8">
      <div className="max-w-2xl mx-auto px-4">
        <h1 className="text-3xl font-bold text-gray-900 mb-8 text-center">
          Next.js CRUD Demo
        </h1>
        
        {/* 添加新项目 */}
        <div className="bg-white rounded-lg shadow p-6 mb-6">
          <h2 className="text-xl font-semibold mb-4">添加新项目</h2>
          <div className="flex gap-3">
            <input
              type="text"
              value={newName}
              onChange={(e) => setNewName(e.target.value)}
              placeholder="输入名称"
              className="flex-1 px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500"
              onKeyPress={(e) => e.key === 'Enter' && addItem()}
            />
            <button
              onClick={addItem}
              className="px-4 py-2 bg-blue-600 text-white rounded-md hover:bg-blue-700 focus:outline-none focus:ring-2 focus:ring-blue-500"
            >
              添加
            </button>
          </div>
        </div>

        {/* 项目列表 */}
        <div className="bg-white rounded-lg shadow">
          <h2 className="text-xl font-semibold p-6 border-b">项目列表</h2>
          {loading ? (
            <div className="p-8 text-center text-gray-500">加载中...</div>
          ) : items.length === 0 ? (
            <div className="p-8 text-center text-gray-500">暂无数据</div>
          ) : (
            <div className="divide-y divide-gray-200">
              {items.map((item) => (
                <div key={item.id} className="p-4 flex items-center justify-between">
                  <div className="flex items-center flex-1">
                    <span className="text-sm text-gray-500 w-12">#{item.id}</span>
                    {editingId === item.id ? (
                      <input
                        type="text"
                        value={editingName}
                        onChange={(e) => setEditingName(e.target.value)}
                        className="flex-1 px-3 py-1 border border-gray-300 rounded focus:outline-none focus:ring-1 focus:ring-blue-500"
                        onKeyPress={(e) => e.key === 'Enter' && updateItem(item.id)}
                        autoFocus
                      />
                    ) : (
                      <span className="flex-1 text-gray-900">{item.name}</span>
                    )}
                  </div>
                  <div className="flex gap-2 ml-4">
                    {editingId === item.id ? (
                      <>
                        <button
                          onClick={() => updateItem(item.id)}
                          className="px-3 py-1 text-sm bg-green-600 text-white rounded hover:bg-green-700"
                        >
                          保存
                        </button>
                        <button
                          onClick={cancelEdit}
                          className="px-3 py-1 text-sm bg-gray-600 text-white rounded hover:bg-gray-700"
                        >
                          取消
                        </button>
                      </>
                    ) : (
                      <>
                        <button
                          onClick={() => startEdit(item)}
                          className="px-3 py-1 text-sm bg-blue-600 text-white rounded hover:bg-blue-700"
                        >
                          编辑
                        </button>
                        <button
                          onClick={() => deleteItem(item.id)}
                          className="px-3 py-1 text-sm bg-red-600 text-white rounded hover:bg-red-700"
                        >
                          删除
                        </button>
                      </>
                    )}
                  </div>
                </div>
              ))}
            </div>
          )}
        </div>
      </div>
    </div>
  );
}
