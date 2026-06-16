#!/usr/bin/env python3
"""
一建市政AI辅导 - 命令行入口
"""
import click
import json
import os
from core.question_bank import QuestionBank
from core.tutoring import TutoringSystem

@click.group()
@click.version_option(version='0.1.0')
def cli():
    """一建市政AI辅导工具"""
    pass

@cli.command()
def start():
    """启动AI辅导会话"""
    click.echo("🎓 一建市政AI辅导系统")
    click.echo("=" * 50)
    
    tutoring = TutoringSystem()
    
    while True:
        click.echo("\n请选择功能：")
        click.echo("1. AI智能答疑")
        click.echo("2. 历年真题练习")
        click.echo("3. 模拟考试")
        click.echo("4. 生成学习计划")
        click.echo("5. 查看错题本")
        click.echo("0. 退出")
        
        choice = click.prompt("请输入选项", type=int, default=0)
        
        if choice == 1:
            tutoring.ai_qa()
        elif choice == 2:
            tutoring.practice_questions()
        elif choice == 3:
            tutoring.simulate_exam()
        elif choice == 4:
            tutoring.generate_study_plan()
        elif choice == 5:
            tutoring.show_wrong_questions()
        elif choice == 0:
            click.echo("👋 再见！祝你考试顺利！")
            break
        else:
            click.echo("❌ 无效选项，请重新选择")

@cli.command()
@click.argument('year', type=int)
def show_questions(year):
    """显示指定年份的真题"""
    qb = QuestionBank()
    questions = qb.get_questions_by_year(year)
    
    if not questions:
        click.echo(f"❌ 未找到{year}年的真题")
        return
    
    click.echo(f"\n📋 {year}年一建市政真题（共{len(questions)}题）")
    click.echo("=" * 50)
    
    for i, q in enumerate(questions, 1):
        click.echo(f"\n【题{i}】{q['question']}")
        click.echo(f"题型：{q['type']}")
        click.echo(f"难度：{'⭐' * q['difficulty']}")
        if q['type'] == '选择题':
            for opt in q['options']:
                click.echo(f"  {opt}")

@cli.command()
def stats():
    """显示题库统计信息"""
    qb = QuestionBank()
    stats = qb.get_statistics()
    
    click.echo("\n📊 题库统计信息")
    click.echo("=" * 50)
    click.echo(f"总题数：{stats['total']}")
    click.echo(f"涵盖年份：{stats['years']}")
    click.echo(f"\n题型分布：")
    for q_type, count in stats['by_type'].items():
        click.echo(f"  {q_type}：{count}题")
    click.echo(f"\n难度分布：")
    for diff, count in stats['by_difficulty'].items():
        click.echo(f"  {'⭐' * int(diff)}：{count}题")

if __name__ == '__main__':
    cli()
