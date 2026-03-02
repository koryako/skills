#!/usr/bin/env python3
"""
亚马逊商品数据采集脚本
提供命令行界面执行采集任务
"""
import asyncio
import json
import os
import sys
import argparse
from datetime import datetime

# 添加父目录到路径以便导入oneliai
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

try:
    from oneliai.client import AIClient
except ImportError:
    print("错误: 请先安装 oneliai-sdk")
    print("运行: pip install oneliai-sdk")
    sys.exit(1)


class AmazonProductCollector:
    """亚马逊商品数据采集器"""
    
    def __init__(self, client_id: str, client_secret: str):
        self.client = AIClient(client_id, client_secret)
        self.data = []
    
    async def search_by_keywords(self, keywords: str, title: str = None) -> str:
        """通过关键词搜索商品"""
        title = title or f"关键词搜索_{keywords}"
        
        print(f"🔍 正在搜索关键词: {keywords}")
        result = await self.client.getAsinfromAmazon(
            title=title,
            keywords=keywords
        )
        
        if result.get("success"):
            missionid = result.get("missionid")
            print(f"✅ 搜索完成，任务ID: {missionid}")
            return missionid
        else:
            print(f"❌ 搜索失败: {result}")
            return None
    
    async def get_products_by_asin(self, asins: list, missionid: str = None) -> dict:
        """通过ASIN获取商品信息"""
        print(f"📦 正在获取 {len(asins)} 个商品信息...")
        
        result = await self.client.getGoodinfofromAmazon(
            asins=asins,
            missionid=missionid
        )
        
        print(f"✅ 商品信息获取完成")
        return result
    
    async def get_product_list(self, missionid: str) -> list:
        """获取产品列表"""
        print(f"📋 正在获取产品列表...")
        
        result = await self.client.productList(missionid=missionid)
        
        products = result.get("data", [])
        print(f"✅ 获取到 {len(products)} 个产品")
        return products
    
    async def get_all_page_data(self, missionid: str) -> list:
        """获取所有分页数据"""
        print(f"📊 正在获取完整数据...")
        
        result = await self.client.getallpageData(missionid=missionid)
        
        data = result.get("data", [])
        print(f"✅ 获取到 {len(data)} 条记录")
        return data
    
    async def full_collection(self, keywords: str = None, asins: list = None, 
                             max_products: int = 50) -> dict:
        """
        完整采集流程
        
        Args:
            keywords: 搜索关键词
            asins: ASIN列表（可选，与keywords二选一）
            max_products: 最大采集商品数
        """
        print("=" * 50)
        print("🚀 亚马逊商品数据采集开始")
        print("=" * 50)
        
        missionid = None
        
        # Step 1: 关键词搜索
        if keywords:
            missionid = await self.search_by_keywords(keywords)
            if not missionid:
                return {"success": False, "error": "关键词搜索失败"}
            
            # 等待采集完成
            await asyncio.sleep(2)
            
            # Step 2: 获取产品列表
            products = await self.get_product_list(missionid)
            
            if not products:
                return {"success": False, "error": "未获取到产品列表"}
            
            # 提取ASIN
            asins = [p.get("asin") for p in products if p.get("asin")]
            print(f"📝 共获取 {len(asins)} 个ASIN")
        
        # Step 3: 限制数量
        if asins:
            asins = asins[:max_products]
            print(f"📌 限制采集数量: {len(asins)}")
            
            # Step 4: 获取商品详情
            await self.get_products_by_asin(asins, missionid)
        
        # Step 5: 获取完整数据
        if missionid:
            self.data = await self.get_all_page_data(missionid)
        
        print("=" * 50)
        print(f"🎉 采集完成，共 {len(self.data)} 条数据")
        print("=" * 50)
        
        return {
            "success": True,
            "missionid": missionid,
            "data": self.data,
            "count": len(self.data)
        }
    
    def save_to_json(self, filename: str = None) -> str:
        """保存为JSON"""
        if not filename:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"amazon_products_{timestamp}.json"
        
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(self.data, f, ensure_ascii=False, indent=2)
        
        print(f"💾 数据已保存到: {filename}")
        return filename
    
    def save_to_csv(self, filename: str = None) -> str:
        """保存为CSV"""
        import csv
        
        if not self.data:
            print("⚠️ 没有数据可保存")
            return None
        
        if not filename:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"amazon_products_{timestamp}.csv"
        
        # 获取所有字段
        fields = set()
        for item in self.data:
            fields.update(item.keys())
        
        with open(filename, 'w', newline='', encoding='utf-8') as f:
            writer = csv.DictWriter(f, fieldnames=list(fields))
            writer.writeheader()
            writer.writerows(self.data)
        
        print(f"💾 CSV已保存到: {filename}")
        return filename
    
    def save_to_excel(self, filename: str = None) -> str:
        """保存为Excel"""
        try:
            import pandas as pd
        except ImportError:
            print("❌ 请安装pandas: pip install pandas openpyxl")
            return None
        
        if not filename:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"amazon_products_{timestamp}.xlsx"
        
        df = pd.DataFrame(self.data)
        df.to_excel(filename, index=False, engine='openpyxl')
        
        print(f"💾 Excel已保存到: {filename}")
        return filename


async def main():
    parser = argparse.ArgumentParser(description="亚马逊商品数据采集工具")
    parser.add_argument("--client-id", required=True, help="OAuth client_id")
    parser.add_argument("--client-secret", required=True, help="OAuth client_secret")
    parser.add_argument("--keywords", help="搜索关键词")
    parser.add_argument("--asins", nargs="+", help="ASIN列表")
    parser.add_argument("--max-products", type=int, default=50, help="最大商品数")
    parser.add_argument("--output", choices=["json", "csv", "excel"], default="json", 
                       help="输出格式")
    parser.add_argument("--filename", help="输出文件名")
    
    args = parser.parse_args()
    
    # 验证参数
    if not args.keywords and not args.asins:
        parser.error("必须提供 --keywords 或 --asins")
    
    # 创建采集器
    collector = AmazonProductCollector(args.client_id, args.client_secret)
    
    # 执行采集
    if args.keywords:
        result = await collector.full_collection(
            keywords=args.keywords,
            max_products=args.max_products
        )
    else:
        # 直接通过ASIN获取
        await collector.get_products_by_asin(args.asins)
        collector.data = await collector.get_all_page_data(args.asins[0] if args.asins else "")
        result = {"success": True, "data": collector.data}
    
    if not result.get("success"):
        print(f"❌ 采集失败: {result.get('error')}")
        return
    
    # 保存结果
    if args.output == "json":
        collector.save_to_json(args.filename)
    elif args.output == "csv":
        collector.save_to_csv(args.filename)
    elif args.output == "excel":
        collector.save_to_excel(args.filename)


if __name__ == "__main__":
    asyncio.run(main())
