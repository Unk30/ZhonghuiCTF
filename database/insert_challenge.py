import sqlite3

connection = sqlite3.connect("ctf.db")

cursor = connection.cursor()

challenges = {
    "1-1": {
        "title": "题目 1-1",
        "category": "Web",
        "points": 30,
        "flag": "wowugotit",
        "description": """
        欢迎来到我们的展示厅!我们有一个产品查询页面，输入产品ID就能看到它的信息。听说有一个隐藏的<br>
        “Flag”产品，你能找到它吗?<br><br>
        URL:<br>
        
        <span>http://{target}/product.php?id=1</span>
        """
    },
    "1-2": {
        "title": "题目 1-2",
        "category": "linux",
        "points": 50,
        "flag": "linuxflag",
        "description": """
        欢迎来到我们的展示厅!我们有一个产品查询页面，输入产品ID就能看到它的信息。听说有一个隐藏的<br>
        “Flag”产品，你能找到它吗?<br><br>
        URL:<br>
        
        <span>http://{target}/product.php?id=1</span>
        """
    },
    "1-3": {
        "title": "题目 1-3",
        "category": "Web",
        "points": 70,
        "flag": "webflag",
        "description": """
        欢迎来到我们的展示厅!我们有一个产品查询页面，输入产品ID就能看到它的信息。听说有一个隐藏的<br>
        “Flag”产品，你能找到它吗?<br><br>
        URL:<br>
        
        <span>http://{target}/product.php?id=1</span>
        """
    },
    "1-4": {
        "title": "题目 1-4",
        "category": "Crypto",
        "points": 50,
        "flag": "cryptoflag",
        "description": """
        欢迎来到我们的展示厅!我们有一个产品查询页面，输入产品ID就能看到它的信息。听说有一个隐藏的<br>
        “Flag”产品，你能找到它吗?<br><br>
        URL:<br>
        
        <span>http://{target}/product.php?id=1</span>
        """
    },
    "1-5": {
        "title": "题目 1-5",
        "category": "linux",
        "points": 50,
        "flag": "linuxflag5",
        "description": """
        欢迎来到我们的展示厅!我们有一个产品查询页面，输入产品ID就能看到它的信息。听说有一个隐藏的<br>
        “Flag”产品，你能找到它吗?<br><br>
        URL:<br>
        
        <span>http://{target}/product.php?id=1</span>
        """
    },
    "2-1": {
        "title": "题目 2-1",
        "category": "Crypto",
        "points": 50,
        "flag": "cryptoflag2-1",
        "description": """
        欢迎来到我们的展示厅!我们有一个产品查询页面，输入产品ID就能看到它的信息。听说有一个隐藏的<br>
        “Flag”产品，你能找到它吗?<br><br>
        URL:<br>
        
        <span>http://{target}/product.php?id=1</span>
        """
    },
    "2-2": {
        "title": "题目 2-2",
        "category": "Crypto",
        "points": 50,
        "flag": "cryptoflag2-2",
        "description": """
        欢迎来到我们的展示厅!我们有一个产品查询页面，输入产品ID就能看到它的信息。听说有一个隐藏的<br>
        “Flag”产品，你能找到它吗?<br><br>
        URL:<br>
        
        <span>http://{target}/product.php?id=1</span>
        """
    },
    "2-3": {
        "title": "题目 2-3",
        "category": "Crypto",
        "points": 50,
        "flag": "cryptoflag2-3",
        "description": """
        欢迎来到我们的展示厅!我们有一个产品查询页面，输入产品ID就能看到它的信息。听说有一个隐藏的<br>
        “Flag”产品，你能找到它吗?<br><br>
        URL:<br>
        
        <span>http://{target}/product.php?id=1</span>
        """
    },
    "2-4": {
        "title": "题目 2-4",
        "category": "Crypto",
        "points": 50,
        "flag": "cryptoflag2-4",
        "description": """
        欢迎来到我们的展示厅!我们有一个产品查询页面，输入产品ID就能看到它的信息。听说有一个隐藏的<br>
        “Flag”产品，你能找到它吗?<br><br>
        URL:<br>
        
        <span>http://{target}/product.php?id=1</span>
        """
    },
    "2-5": {
        "title": "题目 2-5",
        "category": "Crypto",
        "points": 50,
        "flag": "cryptoflag2-5",
        "description": """
        欢迎来到我们的展示厅!我们有一个产品查询页面，输入产品ID就能看到它的信息。听说有一个隐藏的<br>
        “Flag”产品，你能找到它吗?<br><br>
        URL:<br>
        
        <span>http://{target}/product.php?id=1</span>
        """
    },
    "3-1": {
        "title": "题目 3-1",
        "category": "Crypto",
        "points": 50,
        "flag": "cryptoflag3-1",
        "description": """
        欢迎来到我们的展示厅!我们有一个产品查询页面，输入产品ID就能看到它的信息。听说有一个隐藏的<br>
        “Flag”产品，你能找到它吗?<br><br>
        URL:<br>
        
        <span>http://{target}/product.php?id=1</span>
        """
    },
    "3-2": {
        "title": "题目 3-2",
        "category": "Crypto",
        "points": 50,
        "flag": "cryptoflag3-2",
        "description": """
        欢迎来到我们的展示厅!我们有一个产品查询页面，输入产品ID就能看到它的信息。听说有一个隐藏的<br>
        “Flag”产品，你能找到它吗?<br><br>
        URL:<br>
        
        <span>http://{target}/product.php?id=1</span>
        """
    }
}

challenge_data = []

for challenge_id, data in challenges.items():

    challenge_data.append((
        challenge_id,
        data["title"],
        data["category"],
        data["points"],
        data["description"],
        data["flag"]
    ))

cursor.executemany("""
INSERT OR REPLACE INTO challenges
(id, title, category, points, description, flag)
VALUES (?, ?, ?, ?, ?, ?)
""", challenge_data)

connection.commit()

connection.close()

print("Challenges inserted")