// 简化的内存数据库，用于演示（生产环境应使用真实数据库）
export interface DemoItem {
  id: number;
  name: string;
}

// 内存存储
let demoItems: DemoItem[] = [
  { id: 1, name: '示例项目 1' },
  { id: 2, name: '示例项目 2' },
];
let nextId = 3;

export async function getAllDemos(): Promise<DemoItem[]> {
  // 模拟异步操作
  return new Promise((resolve) => {
    setTimeout(() => {
      resolve([...demoItems]);
    }, 100);
  });
}

export async function createDemo(name: string): Promise<{ id: number; name: string }> {
  return new Promise((resolve) => {
    setTimeout(() => {
      const newItem = { id: nextId++, name };
      demoItems.push(newItem);
      resolve(newItem);
    }, 100);
  });
}

export async function updateDemo(id: number, name: string): Promise<boolean> {
  return new Promise((resolve) => {
    setTimeout(() => {
      const index = demoItems.findIndex(item => item.id === id);
      if (index !== -1) {
        demoItems[index].name = name;
        resolve(true);
      } else {
        resolve(false);
      }
    }, 100);
  });
}

export async function deleteDemo(id: number): Promise<boolean> {
  return new Promise((resolve) => {
    setTimeout(() => {
      const index = demoItems.findIndex(item => item.id === id);
      if (index !== -1) {
        demoItems.splice(index, 1);
        resolve(true);
      } else {
        resolve(false);
      }
    }, 100);
  });
}
