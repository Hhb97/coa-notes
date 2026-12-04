// 计算机组成原理目录：数据 → 存储 → 指令 → CPU → 总线/I/O → 考点
window.NAV = [
  {
    id: 'overview', title: '课程地图', desc: '先建立整机视角：冯诺依曼结构、层次模型与性能评价指标',
    children: [
      { title: '入门', children: [
        { title: '学习路线与课程地图', path: 'overview/roadmap' },
        { title: '冯诺依曼结构与性能指标', path: 'overview/von-neumann' }
      ]}
    ]
  },
  {
    id: 'data', title: '数据表示', desc: '数值如何在机器中表示与运算：定点、浮点、校验与字符编码',
    children: [
      { title: '数值表示', children: [
        { title: '数制与数据表示', path: 'data/number-system' },
        { title: '定点数与补码运算', path: 'data/fixed-point' },
        { title: '浮点数与 IEEE 754', path: 'data/floating-point' }
      ]},
      { title: '其他编码', children: [
        { title: '校验码与字符编码', path: 'data/check-code' }
      ]}
    ]
  },
  {
    id: 'memory', title: '存储系统', desc: '从寄存器到辅存的层次结构，Cache 与虚拟存储是核心考点',
    children: [
      { title: '层次与主存', children: [
        { title: '存储层次与局部性原理', path: 'memory/hierarchy' },
        { title: '主存与 DRAM', path: 'memory/dram' }
      ]},
      { title: 'Cache 与虚存', children: [
        { title: 'Cache 映射与替换', path: 'memory/cache' },
        { title: '虚拟存储与地址转换', path: 'memory/virtual' }
      ]}
    ]
  },
  {
    id: 'instruction', title: '指令系统', desc: '指令格式、寻址方式与 ISA 设计取舍',
    children: [
      { title: '指令设计', children: [
        { title: '指令格式与寻址方式', path: 'instruction/format' },
        { title: 'CISC 与 RISC', path: 'instruction/cisc-risc' },
        { title: '指令周期与数据通路', path: 'instruction/cycle' }
      ]}
    ]
  },
  {
    id: 'cpu', title: '中央处理器', desc: 'CPU 结构、控制器与流水线：组成原理最难也最容易考的部分',
    children: [
      { title: '结构与控制器', children: [
        { title: 'CPU 结构与寄存器组织', path: 'cpu/structure' },
        { title: '控制器：硬布线与微程序', path: 'cpu/controller' }
      ]},
      { title: '流水线', children: [
        { title: '指令流水线', path: 'cpu/pipeline' },
        { title: '流水线冒险与解决', path: 'cpu/hazard' }
      ]}
    ]
  },
  {
    id: 'bus', title: '总线', desc: '总线仲裁、时序与现代高速串行总线',
    children: [
      { title: '总线机制', children: [
        { title: '总线仲裁与时序', path: 'bus/arbitration' },
        { title: '现代总线与 PCIe', path: 'bus/pcie' }
      ]}
    ]
  },
  {
    id: 'io', title: '输入输出', desc: 'I/O 编址、中断、DMA 与外部存储设备',
    children: [
      { title: 'I/O 机制', children: [
        { title: 'I/O 接口与编址方式', path: 'io/interface' },
        { title: '中断与 DMA', path: 'io/interrupt-dma' }
      ]},
      { title: '外部设备', children: [
        { title: '存储外设与磁盘', path: 'io/disk' }
      ]}
    ]
  },
  {
    id: 'review', title: '复习与考点', desc: '把公式、题型与易混概念集中整理，适合考前回顾',
    children: [
      { title: '冲刺', children: [
        { title: '组成原理计算题汇总', path: 'review/calculation' },
        { title: '易混概念对比', path: 'review/confusion' }
      ]}
    ]
  }
];
