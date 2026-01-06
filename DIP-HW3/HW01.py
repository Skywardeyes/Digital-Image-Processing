import numpy as np
import matplotlib.pyplot as plt
from scipy.special import erf

# 配置 matplotlib 支持中文显示
plt.rcParams['font.sans-serif'] = ['SimHei', 'Microsoft YaHei', 'DejaVu Sans']  # 用来正常显示中文标签
plt.rcParams['axes.unicode_minus'] = False  # 用来正常显示负号

def contrast_stretch(x, m, E):
    """
    连续对比拉伸函数
    
    参数:
    x: 输入灰度值（归一化到[0,1]）
    m: 中点参数（0 < m < 1）
    E: 斜率控制参数（E > 0）
    
    返回:
    拉伸后的灰度值（归一化到[0,1]）
    """
    # 使用双曲正切版本
    tanh = np.tanh
    
    # 计算分子和分母
    numerator = tanh(E*(x - m)/2) - tanh(-E*m/2)
    denominator = tanh(E*(1 - m)/2) - tanh(-E*m/2)
    
    # 避免除零错误
    if denominator == 0:
        return x
    
    return numerator / denominator

# 或者使用误差函数版本（更平滑）
def contrast_stretch_erf(x, m, E):
    """
    使用误差函数的连续对比拉伸函数
    """
    # 计算分子和分母
    numerator = erf(E*(x - m)/np.sqrt(2)) - erf(-E*m/np.sqrt(2))
    denominator = erf(E*(1 - m)/np.sqrt(2)) - erf(-E*m/np.sqrt(2))
    
    # 避免除零错误
    if denominator == 0:
        return x
    
    return numerator / denominator

def plot_contrast_stretch_family():
    """
    绘制对比拉伸变换族与参数E的关系曲线
    """
    # 生成x值（归一化灰度）
    x = np.linspace(0, 1, 1000)
    
    # 固定m = 0.5（对应L/2）
    m = 0.5
    
    # 不同的E值
    E_values = [0.1, 0.5, 1, 2, 5, 10, 20]
    
    # 设置图形
    plt.figure(figsize=(10, 8))
    
    # 绘制变换曲线
    for E in E_values:
        y = contrast_stretch_erf(x, m, E)
        plt.plot(x, y, label=f'E = {E}', linewidth=2)
    
    # 添加参考线（恒等变换）
    plt.plot(x, x, 'k--', label='恒等变换 (E=0)', linewidth=1.5)
    
    # 标记中点
    plt.plot([m, m], [0, 1], 'k:', alpha=0.5, linewidth=1)
    plt.plot([0, 1], [0.5, 0.5], 'k:', alpha=0.5, linewidth=1)
    plt.plot(m, 0.5, 'ro', markersize=8, label=f'中点 (m={m})')
    
    # 设置图形属性
    plt.xlabel('输入灰度 (归一化到[0,1])', fontsize=12)
    plt.ylabel('输出灰度 (归一化到[0,1])', fontsize=12)
    plt.title('对比拉伸变换族 (固定m=0.5，变化E)', fontsize=14)
    plt.grid(True, alpha=0.3)
    plt.legend(loc='best', fontsize=10)
    plt.axis('equal')
    plt.xlim(0, 1)
    plt.ylim(0, 1)
    
    # 添加文本说明
    plt.text(0.05, 0.95, f'm = {m} (固定)', transform=plt.gca().transAxes, 
             fontsize=10, verticalalignment='top')
    
    plt.show()
    
    # 解释E的作用
    print("参数E对变换曲线的影响：")
    print("1. E → 0: 变换趋近于恒等变换 (y = x)")
    print("2. E 增大: 曲线在x=m处斜率增大，对比度增强")
    print("3. E → ∞: 变换趋近于阶跃函数，在x=m处从0跳变到1")

# 执行绘图
plot_contrast_stretch_family()