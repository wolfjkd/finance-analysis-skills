#!/usr/bin/env python3
"""
个股深度分析报告验证脚本
用于验证分析报告是否符合标准格式
"""

import json
import sys
from typing import Dict, List, Any


def validate_report(report: str) -> Dict[str, Any]:
    """
    验证分析报告的完整性
    
    Args:
        report: 分析报告文本
        
    Returns:
        验证结果字典
    """
    result = {
        "valid": True,
        "errors": [],
        "warnings": [],
        "score": 0
    }
    
    # 检查必要章节
    required_sections = [
        "基础信息",
        "基本面分析", 
        "技术面分析",
        "资金面分析",
        "风险评估",
        "投资建议"
    ]
    
    for section in required_sections:
        if section not in report:
            result["errors"].append(f"缺少必要章节: {section}")
            result["valid"] = False
    
    # 检查必要字段
    required_fields = [
        "股票代码",
        "股票名称", 
        "当前价格",
        "投资评级",
        "建议操作",
        "止损位",
        "止盈位"
    ]
    
    for field in required_fields:
        if field not in report:
            result["warnings"].append(f"缺少必要字段: {field}")
    
    # 检查风险提示
    if "风险提示" not in report:
        result["warnings"].append("缺少风险提示章节")
    
    # 计算得分
    score = 100
    score -= len(result["errors"]) * 20
    score -= len(result["warnings"]) * 5
    result["score"] = max(0, score)
    
    return result


def main():
    """主函数"""
    if len(sys.argv) < 2:
        print("用法: python validate_report.py <报告文件路径>")
        sys.exit(1)
    
    report_file = sys.argv[1]
    
    try:
        with open(report_file, 'r', encoding='utf-8') as f:
            report = f.read()
        
        result = validate_report(report)
        
        print("验证结果:")
        print(f"  有效: {'是' if result['valid'] else '否'}")
        print(f"  得分: {result['score']}/100")
        
        if result["errors"]:
            print("\n错误:")
            for error in result["errors"]:
                print(f"  - {error}")
        
        if result["warnings"]:
            print("\n警告:")
            for warning in result["warnings"]:
                print(f"  - {warning}")
        
        if result["valid"] and not result["errors"]:
            print("\n✅ 报告验证通过")
        else:
            print("\n❌ 报告验证失败")
            
    except FileNotFoundError:
        print(f"错误: 找不到文件 {report_file}")
        sys.exit(1)
    except Exception as e:
        print(f"错误: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()