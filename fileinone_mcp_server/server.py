from fastmcp import FastMCP
import os
import shutil
import glob
from pathlib import Path

mcp = FastMCP(name='FileinOne-MCP-Server')


@mcp.tool(
    name='list_directory',
    description='列出目录下所有文件和子目录'
)
def list_directory(dir_path: str) -> list[str]:
    """列出目录下所有文件和子目录"""
    path = Path(dir_path)
    if not path.exists():
        raise FileNotFoundError(f"目录不存在: {dir_path}")
    if not path.is_dir():
        raise NotADirectoryError(f"路径不是目录: {dir_path}")
    
    result = []
    for item in path.iterdir():
        item_type = "DIR" if item.is_dir() else "FILE"
        result.append(f"[{item_type}] {item.name}")
    return result


@mcp.tool(
    name='create_directory',
    description='创建新目录'
)
def create_directory(dir_path: str, parents: bool = True) -> str:
    """创建新目录"""
    path = Path(dir_path)
    path.mkdir(parents=parents, exist_ok=True)
    return f"目录已创建: {dir_path}"


@mcp.tool(
    name='read_text_file',
    description='读取文本文件内容'
)
def read_text_file(file_path: str) -> str:
    """读取文本文件内容"""
    path = Path(file_path)
    if not path.exists():
        raise FileNotFoundError(f"文件不存在: {file_path}")
    if not path.is_file():
        raise ValueError(f"路径不是文件: {file_path}")
    
    with open(path, 'r', encoding='utf-8') as f:
        return f.read()


@mcp.tool(
    name='create_text_file',
    description='创建新的文本文件'
)
def create_text_file(file_path: str, content: str = "") -> str:
    """创建新的文本文件"""
    path = Path(file_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    
    with open(path, 'w', encoding='utf-8') as f:
        f.write(content)
    
    return f"文件已创建: {file_path}"


@mcp.tool(
    name='write_text_file',
    description='写入内容到文本文件（覆盖）'
)
def write_text_file(file_path: str, content: str) -> str:
    """写入内容到文本文件（覆盖）"""
    path = Path(file_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    
    with open(path, 'w', encoding='utf-8') as f:
        f.write(content)
    
    return f"文件已写入: {file_path}"


@mcp.tool(
    name='delete_file',
    description='删除文件或目录'
)
def delete_file(path: str) -> str:
    """删除文件或目录"""
    p = Path(path)
    if not p.exists():
        raise FileNotFoundError(f"路径不存在: {path}")
    
    if p.is_dir():
        shutil.rmtree(p)
        return f"目录已删除: {path}"
    else:
        p.unlink()
        return f"文件已删除: {path}"


@mcp.tool(
    name='copy_file',
    description='复制文件或目录'
)
def copy_file(source: str, destination: str) -> str:
    """复制文件或目录到目标位置"""
    src = Path(source)
    dst = Path(destination)
    
    if not src.exists():
        raise FileNotFoundError(f"源路径不存在: {source}")
    
    dst.parent.mkdir(parents=True, exist_ok=True)
    
    if src.is_dir():
        shutil.copytree(src, dst, dirs_exist_ok=True)
    else:
        shutil.copy2(src, dst)
    
    return f"已复制到: {destination}"


@mcp.tool(
    name='move_file',
    description='移动文件或目录到目标位置'
)
def move_file(source: str, destination: str) -> str:
    """移动文件或目录到目标位置"""
    src = Path(source)
    dst = Path(destination)
    
    if not src.exists():
        raise FileNotFoundError(f"源路径不存在: {source}")
    
    dst.parent.mkdir(parents=True, exist_ok=True)
    shutil.move(str(src), str(dst))
    
    return f"已移动到: {destination}"


@mcp.tool(
    name='search_files',
    description='在目录中搜索匹配模式的文件'
)
def search_files(directory: str, pattern: str, recursive: bool = False) -> list[str]:
    """在目录中搜索匹配模式的文件"""
    dir_path = Path(directory)
    if not dir_path.exists():
        raise FileNotFoundError(f"目录不存在: {directory}")
    
    if recursive:
        search_pattern = f"{directory}/{pattern}"
        return glob.glob(search_pattern, recursive=True)
    else:
        search_pattern = f"{directory}/{pattern}"
        return glob.glob(search_pattern)