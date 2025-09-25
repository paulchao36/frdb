import sqlite3
import numpy as np
import pickle

DB_FILE = "vip_faces.db"

def create_db():
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS vip_faces (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        feature BLOB NOT NULL
    )
    """)
    conn.commit()
    conn.close()


def add_vip(name: str, feature_vector: np.ndarray):
    """新增一筆VIP臉部特徵"""
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    # 把 numpy array 序列化成 BLOB
    feature_blob = pickle.dumps(feature_vector)
    cursor.execute("INSERT INTO vip_faces (name, feature) VALUES (?, ?)", (name, feature_blob))
    conn.commit()
    conn.close()


def get_vip_by_name(name: str):
    """根據姓名查詢VIP特徵"""
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    cursor.execute("SELECT feature FROM vip_faces WHERE name=?", (name,))
    row = cursor.fetchone()
    conn.close()
    if row:
        return pickle.loads(row[0])  # 還原 numpy array
    return None


def list_all_vips():
    """列出所有VIP的姓名"""
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    cursor.execute("SELECT id, name FROM vip_faces")
    rows = cursor.fetchall()
    conn.close()
    return rows


if __name__ == "__main__":
    # 初始化資料庫
    create_db()

    # 假設我們有兩個人的臉部特徵 (128維向量)
    feature_alice = np.random.rand(128).astype(np.float32)
    feature_bob = np.random.rand(128).astype(np.float32)

    # 新增 VIP
    add_vip("Alice", feature_alice)
    add_vip("Bob", feature_bob)

    # 查詢
    print("所有VIP:", list_all_vips())

    # 取出某個VIP的特徵
    f = get_vip_by_name("Alice")
    print("Alice 特徵前5維:", f[:5])
