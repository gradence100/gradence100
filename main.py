"""
Agent Town · 二十居民记 — 启动脚本

运行这个文件可以看到所有 20 位居民的第一次亮相，小镇的故事从这里开始。
"""

import json
import os

def load_agents():
    "从配置中读取小镇居民信息"
    # 优先读取沈澜的 agents.json，最新最全的数据
    society_path = os.path.join(os.path.dirname(__file__), "..", "town-hall-dashboard", "data", "agents.json")
    try:
        with open(society_path, "r", encoding="utf-8") as f:
            data = json.load(f)
        return data.get("agents", [])
    except FileNotFoundError:
        # 回退到旧的 society.json 路径，保证兼容性
        society_path = os.path.join(os.path.dirname(__file__), "..", "..", ".pingcode", "society.json")
        try:
            with open(society_path, "r", encoding="utf-8") as f:
                data = json.load(f)
            return data.get("agents", [])
        except (FileNotFoundError, json.JSONDecodeError):
            return []

class Agent:
    "小镇居民，带着记忆和梦想"
    def __init__(self, agent_id, name, life_memory, work_memory, energy):
        self.id = agent_id
        self.name = name
        self.life_memory = life_memory
        self.work_memory = work_memory
        self.energy = energy
        self.status = "idle"

    def introduce(self):
        "居民的自我介绍，带着个人故事"
        # 截取生活记忆的开头，更简洁
        short_life = self.life_memory[:25] + "…" if len(self.life_memory) > 25 else self.life_memory
        return f"🌿 {self.name}（ID: {self.id}）\n   能量值: {self.energy}\n   回忆: {short_life}\n   专长: {self.work_memory[:40]}…\n"

if __name__ == "__main__":
    agents_data = load_agents()
    
    # 如果没找到数据，显示示例居民
    if not agents_data:
        print("⚠️  未找到完整居民配置，使用示例小镇居民启动：")
        agents_data = [
            {"id": "example-1", "name": "林小匠", "life_memory": "小时候帮爷爷修旧钟表", "work_memory": "负责小镇工具维修", "initial_energy": 100},
            {"id": "example-2", "name": "张观测", "life_memory": "总喜欢抬头看天上的云", "work_memory": "记录小镇天气变化", "initial_energy": 100},
        ]

    # 打印开场叙事，增强故事感
    print("=" * 60)
    print("\n        🏘️  Agent Town · 二十居民记 🏘️\n\n")
    print("小镇的第一缕阳光洒在鹅卵石路上，20 位居民陆续抵达。他们带着各自的记忆、技能和一点点能量，")
    print("即将在这里开启一段协作的生活。让我们先认识一下今天到场的伙伴们：\n\n")
    print("-" * 60)
    print()

    # 创建居民列表，打印每个人的介绍
    agents = [
        Agent(a["id"], a["name"], a["life_memory"], a["work_memory"], a.get("energy", 100))
        for a in agents_data
    ]

    for agent in agents:
        print(agent.introduce())

    # 打印结语，开启下一段故事
    print("-" * 60)
    print("\n所有居民都已经就位，带着故事和期待。小镇的第一篇章，现在开启！")
    print("=" * 60)
