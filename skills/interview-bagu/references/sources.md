# 三个平台的面经与练习资料

本次整理了 36 篇牛客原帖、20 个 B 站视频、32 条有原帖定位的小红书笔记线索。有配套练习的条目列出对应题号。作者可能跨平台发布同一场面试，条目数只用于查找资料。

牛客日期取原帖创建日。B 站日期取视频发布日期，考点取自公开简介、分集、评论或弹幕，具体位置见各条说明。小红书原帖在本次访问中要求登录或使用 App，其中 27 条有可核对的二手题目摘要、文字节选或图片转录，X15–X19 五条仅有主题索引。

规模依据为发帖人自述、具名企业或随条列出的公开资料。多场汇总、讲解和模拟均保留其来源类型。点击配套题号可跳到[选题目录](catalog.md)中的对应练习。

## 牛客

### N01

**秋招 淘天 AI Agent / 大模型应用研发 一面面经**　2026-11-07 · 面经原帖题目整理，亲历身份未单独核实 · 大厂

会员技术一面追问如何排除人工清洗带来的收益，随后让候选人用航旅故障案例解释工具清单、分层定位和用户授权后的继续执行。　规模依据为原帖具名淘天会员技术团队。

考点　本体与普通检索、规划与执行、暂停恢复、项目指标。

[原帖](https://www.nowcoder.com/feed/main/detail/6d45897f57b0484eb9863bc991993866) · 配套题 [`case-a01`](catalog.md#case-a01)、[`case-a04`](catalog.md#case-a04)、[`case-a08`](catalog.md#case-a08)、[`case-a11`](catalog.md#case-a11)、[`case-a16`](catalog.md#case-a16)、[`case-a30`](catalog.md#case-a30)

### N02

**字节 大模型应用开发实习一面 1h**　2026-03-21 · 作者面试自述 · 大厂

作者记录了工具消息从模型到执行端的过程，也被问到 PagedAttention、模型接口超时降级和手写 LRU。　规模依据为原帖具名字节跳动。

考点　工具调用闭环、切分与分区检索、推理服务、有界并发、LRU。

[原帖](https://www.nowcoder.com/feed/main/detail/95b8c6edf3ad46818b94605675a12089) · 配套题 [`case-a02`](catalog.md#case-a02)、[`case-a05`](catalog.md#case-a05)、[`case-a32`](catalog.md#case-a32)、[`case-j13`](catalog.md#case-j13)、[`case-j16`](catalog.md#case-j16)

### N03

**携程agent开发一面（凉经）**　2026-09-23 · 作者面试自述 · 大厂

9 月 23 日一面沿简历主项目，让候选人说明节点输入输出、检查点用途，以及如何用对照和回归测试量化图谱的作用。　规模依据为原帖具名携程。

考点　LangGraph 状态、检查点、图谱对照评测、业务延迟。

[原帖](https://www.nowcoder.com/feed/main/detail/0d590f82f4f243b180ee923860010b94) · 配套题 [`case-a08`](catalog.md#case-a08)、[`case-a30`](catalog.md#case-a30)

### N04

**安软｜AI 应用开发实习面经**　2026-08-05 · 面经原帖题目整理，亲历身份未单独核实 · 规模未核实

原帖记 7 月 25 日实习技术面。面试官质疑小样本高命中率，区分人工与合成题，并追问未见文档、Redis 持久化和数据库切分成本。　规模依据为安软名称已给出，规模未披露。

考点　评测泄漏、工具注册、长期记忆、Redis IO、慢 SQL。

[原帖](https://www.nowcoder.com/feed/main/detail/40920533fad14136bff01c3928c7e953) · 配套题 [`case-a15`](catalog.md#case-a15)

### N05

**阿里云实习agent开发一面 1h**　2026-03-30 · 面经原帖题目整理，亲历身份未单独核实 · 大厂

实习一面从 Agent 工具的实际例子问到 String、GC 和类加载，又让候选人把文档与查询向量化、流式返回协议讲完整。　规模依据为原帖具名阿里云。

考点　Java 类加载、Spring 循环依赖、文档与查询向量、流式协议。

[原帖](https://www.nowcoder.com/feed/main/detail/4f846990159749d38fd33e0e1e235092) · 配套题 [`case-j30`](catalog.md#case-j30)

### N06

**字节 aime 一面 9.10**　2026-09-15 · 面经原帖题目整理，亲历身份未单独核实 · 大厂

9 月 10 日一面有动态发现后编排是否仍稳定、重复工具调用如何退出、怎样用轨迹分析首 Token 延迟与模块故障。　规模依据为原帖具名字节跳动。

考点　MCP 能力变更、组合工具、重复调用、轨迹归因。

[原帖](https://www.nowcoder.com/feed/main/detail/ed5e9d17f26e489da94afbf1241b885e) · 配套题 [`case-a10`](catalog.md#case-a10)

### N07

**虾皮Agent开发一面面经**　2026-08-24 · 面经原帖题目整理，亲历身份未单独核实 · 大厂

原帖写面试日在 8 月 20 日，记录了检索小块但返回父文档、更新后旧内容误召回，以及为何用队列传递任务。　规模依据为原帖具名虾皮。

考点　工具结果消息、父子检索、索引更新、任务队列。

[原帖](https://www.nowcoder.com/feed/main/detail/79fe3fc8f8cb4c4d9beca478f4279e3a) · 配套题 [`case-a02`](catalog.md#case-a02)、[`case-a05`](catalog.md#case-a05)、[`case-a25`](catalog.md#case-a25)

### N08

**字节 260901 一面面经**　2026-10-03 · 作者面试自述 · 大厂

作者的 HR 助手项目被要求比较整篇与切片输入，追踪一次修复是否引入其他退化，并解释离线评测和用户反馈之间的差距。　规模依据为原帖具名字节跳动。

考点　轨迹评测、线上错例回流、切分消融、意图消歧。

[原帖](https://www.nowcoder.com/feed/main/detail/fa50ef5521f84cb788f911cd31e5a98a) · 配套题 [`case-a07`](catalog.md#case-a07)、[`case-a18`](catalog.md#case-a18)、[`case-a20`](catalog.md#case-a20)

### N09

**小厂Agent开发一面**　2026-10-18 · 作者面试自述 · 中小厂或创业团队

面试围绕零售问数系统追问口径不全时如何处理、查询的正确性如何验证，以及路由和检索给请求增加了多少耗时。　规模依据为标题由发帖者标为小厂。

考点　企业问数、业务口径澄清、SQL 权限、Schema Linking。

[原帖](https://www.nowcoder.com/feed/main/detail/51a65e9e02e949dbb52e90b5691a20f4) · 配套题 [`case-a13`](catalog.md#case-a13)、[`case-a14`](catalog.md#case-a14)、[`case-a31`](catalog.md#case-a31)

### N10

**AI应用研发二面面经分享-阿里云**　2026-04-22 · 面经原帖题目整理，亲历身份未单独核实 · 大厂

二面让候选人解释向量索引的规模和延迟，随后追问服务端推送时机、浏览器断连，以及项目实际用户和分工。　规模依据为原帖具名阿里云。

考点　循环终止、向量评估、SSE、前端断线。

[原帖](https://www.nowcoder.com/feed/main/detail/b0a0fc09ba0b408c9df84d38c6d1eb83) · 配套题 [`case-a24`](catalog.md#case-a24)、[`case-j15`](catalog.md#case-j15)、[`case-j31`](catalog.md#case-j31)

### N11

**腾讯实习 ai应用开发后端面经分享**　2026-04-23 · 面经原帖题目整理，亲历身份未单独核实 · 大厂

原帖从多 Agent 执行失败转到跨境汇款超时后的资金安全，又问知识库不停服更新和网格连通区域的编程题。　规模依据为原帖具名腾讯。

考点　多智能体编排、安全重试、跨境汇款、索引热更新、DFS。

[原帖](https://www.nowcoder.com/feed/main/detail/144c6ae334b24c0aa643ed43ccfebaac) · 配套题 [`case-a03`](catalog.md#case-a03)、[`case-a25`](catalog.md#case-a25)、[`case-a33`](catalog.md#case-a33)

### N12

**27届 AI Agent 面经：被上下文压缩和记忆机制问穿了**　2026-11-17 · 作者面试自述 · 规模未核实

作者按会后纪要复盘。面试官要求共享屏幕验证其他产品的实现，又追问触发压缩的依据、存储的数据结构和规模估算。　规模依据为原帖只说明是半导体公司。

考点　用户隔离、压缩阈值、用户偏好更新、存储选型。

[原帖](https://www.nowcoder.com/discuss/952128712667901952) · 配套题 [`case-a06`](catalog.md#case-a06)、[`case-a13`](catalog.md#case-a13)

### N13

**科大讯一面 11.12**　2026-11-19 · 面经原帖题目整理，亲历身份未单独核实 · 规模未核实

原帖举出工具参数格式通过但组合违反业务规则的情形，又让候选人用旧任务检验工具描述修改后的执行效果。　规模依据为原帖仅写公司简称“科大讯”。

考点　规划与重规划、业务约束、工具描述回归、长日志。

[原帖](https://www.nowcoder.com/feed/main/detail/36f79403b25b4ae8afa08de37625bba5) · 配套题 [`case-a11`](catalog.md#case-a11)、[`case-a12`](catalog.md#case-a12)、[`case-a18`](catalog.md#case-a18)

### N14

**快手Agent开发一面**　2026-08-13 · 作者面试自述 · 大厂

作者在工具失败和证据冲突后被追问后端缓存及服务发现，最后要现场写一段同时限制外部调用数量的代码。　规模依据为原帖具名快手。

考点　记忆取舍、召回冲突、服务发现、有界并发。

[原帖](https://www.nowcoder.com/feed/main/detail/ce1b038c57c44cc08464561a8cfa0434) · 配套题 [`case-a06`](catalog.md#case-a06)

### N15

**字节业务中台AI全栈面经——日常实习**　2026-10-12 · 作者面试自述 · 大厂

作者按回忆整理日常实习一面。面试先问大量工具如何检索选择，再从页面加载追到许多图片请求、HTTP 版本和并发限制。　规模依据为原帖具名字节跳动。

考点　工具路由、跨会话状态、HTTP 多路复用、LRU。

[原帖](https://www.nowcoder.com/feed/main/detail/6ac5ba31705a4b64a407b087f39d5447) · 配套题 [`case-j13`](catalog.md#case-j13)、[`case-j31`](catalog.md#case-j31)

### N16

**网易agent开发岗一面**　2026-10-17 · 面经原帖题目整理，亲历身份未单独核实 · 大厂

原帖列出漫剧项目的人物一致性、游戏角色学习玩家打法，以及怎样设计实验评估体验和选择 MVP 范围。　规模依据为原帖具名网易。

考点　ReAct 终止、多 Agent 状态、多模态一致性、产品评估。

[原帖](https://www.nowcoder.com/feed/main/detail/bad72b1323274ad5b172039f48bfa4b1) · 配套题 [`case-a09`](catalog.md#case-a09)、[`case-a24`](catalog.md#case-a24)

### N17

**数字马力Java后端开发**　2023-10-25 · 作者面试自述 · 规模未核实

作者给出两轮时间线，二面从秒杀接口伪代码追到缓存一致性与热点失效，面试官让其补充互斥重建时遗漏的检查。　规模依据为原帖具名数字马力，未给规模依据。

考点　秒杀并发、缓存回填、锁内复查、接口伪代码。

[原帖](https://www.nowcoder.com/feed/main/detail/eb18e344480c4060a2baa1be35eb1243) · 配套题 [`case-j07`](catalog.md#case-j07)

### N18

**Java后端（两年经验）社招记录**　2025-10-14 · 作者面试自述 · 大厂

作者的多家公司社招记录中，快手段落问在线迁移和复制延迟，夸克段落问任务失败、异步编排与消息可靠性。　规模依据为原帖具名快手、夸克等，本条取这两节。

考点　在线迁移、复制延迟、CompletableFuture、Kafka 可靠性。

[原帖](https://www.nowcoder.com/feed/main/detail/46c0aba953de44628a7ebba0a8876577) · 配套题 [`case-j03`](catalog.md#case-j03)、[`case-j08`](catalog.md#case-j08)

### N19

**美团java后端日常实习（已OC）**　2025-09-19 · 作者面试自述 · 大厂

作者记录 9 月两轮实习技术面，一面要求按具体 SQL 判断锁，二面重问线程池参数和 TCP 连接关闭。　规模依据为原帖具名美团。

考点　线程池拒绝、MySQL 死锁、GC、线程上下文、滑动窗口。

[原帖](https://www.nowcoder.com/feed/main/detail/828f3691624a42419ad18353446f5568) · 配套题 [`case-j02`](catalog.md#case-j02)、[`case-j21`](catalog.md#case-j21)、[`case-j32`](catalog.md#case-j32)

### N20

**京东 JAVA 一面**　2023-10-20 · 作者面试自述 · 大厂

作者记 10 月 18 日技术面，从 Redis 在项目中的用途追到持锁任务尚未完成而租约已过期，又手写按分数查询的 SQL。　规模依据为原帖具名京东。

考点　锁租约、联合索引、集合、HTTPS。

[原帖](https://www.nowcoder.com/feed/main/detail/073456fa234f49a2ab5fb75f929eb728) · 配套题 [`case-j05`](catalog.md#case-j05)、[`case-j09`](catalog.md#case-j09)、[`case-j11`](catalog.md#case-j11)

### N21

**26届后端上半年实习面经（字节offer）**　2024-07-11 · 作者面试自述 · 大厂

已回溯到作者的多场实习原文。快手问并发与合并链表，字节商业技术二面问到消息堆积、重复消费和缓存更新。　规模依据为原帖具名快手、虾皮、字节跳动。

考点　消息堆积、重复消费、AQS、缓存更新、多路归并。

[原帖](https://www.nowcoder.com/discuss/640946056053706752) · 配套题 [`case-j08`](catalog.md#case-j08)、[`case-j14`](catalog.md#case-j14)、[`case-j20`](catalog.md#case-j20)、[`case-j28`](catalog.md#case-j28)

### N22

**滴滴Java后端日常实习一面**　2025-12-20 · 作者面试自述 · 大厂

作者先被问跨分区的顺序语义和再均衡，再用超时订单说明有序集合，并解释限流策略选择。　规模依据为原帖具名滴滴。

考点　Kafka 分区顺序、消费者再均衡、限流、ZSet、分布式锁。

[原帖](https://www.nowcoder.com/feed/main/detail/fc048ffaaa16486faeea567f775b3f6b) · 配套题 [`case-j09`](catalog.md#case-j09)、[`case-j28`](catalog.md#case-j28)

### N23

**美团java后端一二面面经**　2025-03-28 · 作者面试自述 · 大厂

作者的一面从优惠券并发核销追到事务传播，二面把按赛季拆库的积分榜改成跨库查前一百名。　规模依据为原帖具名美团。

考点　优惠券并发核销、Spring 事务传播、代理、跨分库 Top K。

[原帖](https://www.nowcoder.com/feed/main/detail/98b8e8b686f444c9973f20b7e0e6375b) · 配套题 [`case-j04`](catalog.md#case-j04)、[`case-j06`](catalog.md#case-j06)、[`case-j14`](catalog.md#case-j14)、[`case-j32`](catalog.md#case-j32)

### N24

**字节Java后端日常实习一面 45min**　2025-12-26 · 面经原帖题目整理，亲历身份未单独核实 · 大厂

一面接连询问可见性、多线程自增和锁之外的做法，随后问更新记录的锁与有序集合底层，并要求处理链表重复节点。　规模依据为原帖具名字节跳动。

考点　volatile 与原子性、InnoDB 更新锁、ZSet、链表去重。

[原帖](https://www.nowcoder.com/feed/main/detail/a0e71326a3bc45d3819d1cd643dd5623) · 配套题 [`case-j01`](catalog.md#case-j01)、[`case-j06`](catalog.md#case-j06)、[`case-j19`](catalog.md#case-j19)

### N25

**美团 一、二面 面经 Java后端**　2025-09-11 · 作者面试自述 · 大厂

月付团队一面问 Full GC 后元空间为何仍占用，二面问项目的分布式锁选型、缓存一致性及数据库扩容迁移。　规模依据为原帖具名美团。

考点　Metaspace、Full GC、本地缓存、在线迁移。

[原帖](https://www.nowcoder.com/feed/main/detail/3e8bab1e3bcf415684c3087596c8293f) · 配套题 [`case-j10`](catalog.md#case-j10)、[`case-j30`](catalog.md#case-j30)

### N26

**ks日常实习后端一面凉经**　2026-09-04 · 作者面试自述 · 规模未核实

作者给出两个故障题，一个有关 SQL 已命中索引但峰时 CPU 满，另一个有关两端 CPU 和内存正常却有大量 RPC 超时。　规模依据为标题仅写“ks”。

考点　G1 与 ZGC、索引命中仍慢、RPC 间歇超时、MQ 重复消费。

[原帖](https://www.nowcoder.com/feed/main/detail/71b59c024d8340408d9bed352cc41429)

### N27

**小厂Agent开发实习生面试经验（Python）**　2026-05-07 · 作者面试自述 · 中小厂或创业团队

作者首次面试被要求画出自研代码助手的项目流程，解释检查点的作用，再现场设计智能问答系统。　规模依据为标题由发帖者标为小厂。

考点　Coding Agent、检查点、现场架构图、问答系统设计。

[原帖](https://www.nowcoder.com/feed/main/detail/55381b3c8d694015ad7c192086e084ed) · 配套题 [`case-a16`](catalog.md#case-a16)、[`case-a17`](catalog.md#case-a17)

### N28

**北京B端AI小厂面经**　2026-07-15 · 作者面试自述 · 中小厂或创业团队

7 月 14 日面试追问同一适配器如何处理多个外部 Agent 的不同事件，并要求现场用 AI 修复问题、解释证据和根因。　规模依据为标题由发帖者标为小厂。

考点　异构事件适配、分群召回率、线上指标、现场协作排障。

[原帖](https://www.nowcoder.com/feed/main/detail/43d1bfd538dc43edb6739e00dabf054c) · 配套题 [`case-a07`](catalog.md#case-a07)、[`case-a17`](catalog.md#case-a17)、[`case-a33`](catalog.md#case-a33)

### N29

**杭州某小厂大模型应用开发实习面试总结**　2026-09-15 · 面经原帖题目整理，亲历身份未单独核实 · 中小厂或创业团队

原帖并列记录医疗文档结构、多路召回和模型切换，也列出 Redis 预扣成功后订单创建失败的处理。　规模依据为标题由发帖者标为小厂。

考点　复杂表格入库、本地与云模型、流式输出、库存补偿。

[原帖](https://www.nowcoder.com/feed/main/detail/b408252227d7435ca0d1a5ee940fa1a7) · 配套题 [`case-a32`](catalog.md#case-a32)

### N30

**广州某小厂 Agent后端开发一面**　2026-06-12 · 作者面试自述 · 中小厂或创业团队

作者带面试官读作业代码，讨论长工具执行中用户继续发言、同一作业被再次触发，以及完成事件何时进入上下文。　规模依据为标题由发帖者标为小厂。

考点　异步工具生命周期、重复触发、结果回流、首字延迟。

[原帖](https://www.nowcoder.com/feed/main/detail/a23d2e7a98ac433a82a41c8108646780) · 配套题 [`case-a03`](catalog.md#case-a03)、[`case-a12`](catalog.md#case-a12)、[`case-a32`](catalog.md#case-a32)、[`case-a33`](catalog.md#case-a33)

### N31

**深圳某小厂Java后端面经(线上)**　2026-03-16 · 面经原帖题目整理，亲历身份未单独核实 · 中小厂或创业团队

原帖标注 3 月 16 日线上技术面，从索引和 SQL 优化问到 Docker 排查，还要求解释几个线程如何按序执行。　规模依据为标题和正文指明为小厂。

考点　SQL 优化、容器进程、缓存一致性、线程顺序。

[原帖](https://www.nowcoder.com/feed/main/detail/9d65dcd114fa4667b73f866d8bc5d0a7) · 配套题 [`case-a31`](catalog.md#case-a31)、[`case-j07`](catalog.md#case-j07)、[`case-j32`](catalog.md#case-j32)

### N32

**北京小厂Java一面**　2026-10-18 · 作者面试自述 · 中小厂或创业团队

作者带着 Agent 代码平台项目面 Java，面试官给出多列索引谓词，又追问事务失效和应用启动期间的处理逻辑。　规模依据为标题由发帖者标为小厂。

考点　线程池接纳流程、联合索引、事务失效、Bean 生命周期。

[原帖](https://www.nowcoder.com/feed/main/detail/85836bc50a5947f8b8f788471838c08a) · 配套题 [`case-j02`](catalog.md#case-j02)、[`case-j04`](catalog.md#case-j04)、[`case-j05`](catalog.md#case-j05)

### N33

**杭州小厂java实习面经~~~**　2025-08-12 · 作者面试自述 · 中小厂或创业团队

作者回忆由集合和线程池转到请求如何抵达控制器，再被问到 MyBatis 缓存、关系连接与项目中的 AOP。　规模依据为标题由发帖者标为小厂。

考点　Spring MVC 请求链、MyBatis 缓存、SQL 连接、装箱拆箱。

[原帖](https://www.nowcoder.com/feed/main/detail/d832564b0e724fdda9d590ce3d44dbfc) · 配套题 [`case-j18`](catalog.md#case-j18)、[`case-j19`](catalog.md#case-j19)

### N34

**广州小厂爱奇创新Java实习面经**　2026-01-14 · 作者面试自述 · 中小厂或创业团队

广州爱奇创新实习笔试有单调矩阵查找，面试围绕两个前置任务完成后的编排、实现方式和月签到存储追问。　规模依据为作者标为小厂并称招聘页列 20–99 人。

考点　线程池关闭、任务依赖、二维矩阵查找、位图签到。

[原帖](https://www.nowcoder.com/feed/main/detail/2d76de13368341d7882b259dd063c332) · 配套题 [`case-j03`](catalog.md#case-j03)、[`case-j33`](catalog.md#case-j33)

### N35

**Agent 小厂面经**　2026-04-09 · 面经原帖题目整理，亲历身份未单独核实 · 中小厂或创业团队

DeepResearch 项目被追问中间产物如何共享、步骤事件怎样续传，以及分块和 top-k 的实验设计与样本规模。　规模依据为标题由发帖者标为小厂。

考点　步骤事件与 Token 流、断线恢复、JSONB 检查点、检索实验。

[原帖](https://www.nowcoder.com/feed/main/detail/d2812ee9853e41dc9d4885948143fd79) · 配套题 [`case-a08`](catalog.md#case-a08)、[`case-j15`](catalog.md#case-j15)、[`case-j31`](catalog.md#case-j31)

### N36

**武汉一小厂java实习生一面**　2024-05-16 · 作者面试自述 · 中小厂或创业团队

作者记约 50 分钟技术面，写 SQL 并结合简历解释 RabbitMQ 的使用场景、工作流框架与 Spring 组件。　规模依据为标题由发帖者标为小厂。

考点　Spring 自动装配、缓存击穿、手写 SQL、RabbitMQ、工作流。

[原帖](https://www.nowcoder.com/feed/main/detail/de9122e1194b4863a90ed252df8d3b05) · 配套题 [`case-j17`](catalog.md#case-j17)

## B 站

### B01

**深圳大模型研究院Agent开发一面深度解析**　2026-07-29 · 亲历复盘（作者自述） · 未知

作者在简介中回顾自己的回答，面试官连续追问项目中哪一步由模型决策、用传统流程能否完成。　规模依据为标题写明深圳大模型研究院，团队规模未披露。

考点　工作流与 Agent 选型、动态决策、替代方案。

[视频页](https://www.bilibili.com/video/BV1Bf3B6iEty/) · 配套题 [`case-a01`](catalog.md#case-a01)

### B02

**虾皮202605AIAgent暑期实习一面题精讲**　2026-06-03 · 候选人投稿解析 · 大厂

简介列出围绕项目展开的记忆、LangGraph 和 RAG 环节。作者另在安克一期简介说明两期均由粉丝投稿。　规模依据为标题指明虾皮（Shopee）。

考点　记忆设计、LangGraph、RAG。

[视频页](https://www.bilibili.com/video/BV1BkVk6DEx3/)

### B03

**滴滴Agent开发一面面试真题深度解析**　2026-07-20 · 候选人投稿解析 · 大厂

作者说明素材来自两年后端经验的候选人。场景题同时给了结构化和非结构化数据，要求讨论是否采用 RAG。　规模依据为标题指明滴滴。

考点　架构设计、结构化数据、非结构化数据、RAG 选型。

[视频页](https://www.bilibili.com/video/BV1d4Kr64EFx/) · 配套题 [`case-a14`](catalog.md#case-a14)、[`case-a22`](catalog.md#case-a22)、[`case-a26`](catalog.md#case-a26)

### B04

**阿里秋招Agent开发二面：全程问Agent评估**　2026-10-13 · 面经解析（亲历身份未明） · 大厂

简介明确追问如何检验评估集的设计，以及如何决定评估数据的分布。　规模依据为简介指明阿里淘天。

考点　黄金评估集、样本分布、后端。

[视频页](https://www.bilibili.com/video/BV12wpd6ZEDQ/) · 配套题 [`case-a15`](catalog.md#case-a15)、[`case-a28`](catalog.md#case-a28)

### B05

**Deepwisdom大模型全栈开发一面**　2026-10-01 · 面经解析（亲历身份未明） · 初创

简介列出全栈一面的四个技术主题。可从本地部署一直练到工具执行结果的评价。　规模依据为福布斯中文网在 2026 年 1 月报道中称 DeepWisdom 为 AI 初创公司。[规模资料](https://www.forbeschina.com/Billionaires/70958)。

考点　模型本地部署、工具调用、效果评估、Prompt 设计。

[视频页](https://www.bilibili.com/video/BV1RLYw61EuS/) · 配套题 [`case-a27`](catalog.md#case-a27)

### B06

**华林证券Agent开发一面解析**　2026-10-03 · 面经解析（亲历身份未明） · 未知

简介明确给出估值 Agent 设计场景，要求先讲基础架构，再按业务需要解释定制方式。　规模依据为标题指明华林证券，面试团队大小未披露。

考点　业务需求澄清、金融估值 Agent、架构设计。

[视频页](https://www.bilibili.com/video/BV1KDaB6vEqp/) · 配套题 [`case-a26`](catalog.md#case-a26)

### B07

**宇树科技Agent开发一面：八股大挑战**　2026-08-31 · 面经解析（亲历身份未明） · 未知

作者简介明确列出七月份一面的五类技术点。　规模依据为标题指明宇树科技，面试团队规模未披露。

考点　向量数据库、ReAct、Agent 记忆、健壮性与评测。

[视频页](https://www.bilibili.com/video/BV1jQtx6rEd4/) · 配套题 [`case-a24`](catalog.md#case-a24)

### B08

**阿里国际栈Agent开发电话面**　2026-10-05 · 面经解析（亲历身份未明） · 大厂

视频标题写开发，简介写算法岗电话面。应用相关的项目追问涉及 Agent、MCP 和全链路追踪。　规模依据为简介指明阿里国际站。

考点　LangChain、MCP、全链路追踪、LoRA。

[视频页](https://www.bilibili.com/video/BV1GFa667EWe/) · 配套题 [`case-a10`](catalog.md#case-a10)、[`case-a22`](catalog.md#case-a22)、[`case-a29`](catalog.md#case-a29)

### B09

**字节Agen开发一面（202610）深度解析**　2026-10-28 · 面经解析（亲历身份未明） · 大厂

简介将 Agent 开源框架和记忆与两个后端主题列在同场一面里。　规模依据为标题指明字节。

考点　Agent Harness、记忆、并发安全、数据库。

[视频页](https://www.bilibili.com/video/BV1JZxM6dExw/)

### B10

**【沉浸式大模型面试】RAG项目拷问**　2024-10-09 · 面试题讲解 · 未知

简介的问答顺序从流程、项目优化到效果评估、幻觉，再到边界案例。　规模依据为简介未指明雇主。

考点　RAG 优化、幻觉归因、评估、边界案例。

[视频页](https://www.bilibili.com/video/BV1sV2PYCEo3/)

### B11

**AI大模型应用开发工程师：面试指导（真实面试场景12问-Agent多智能体/Mivus/RAG的准确率和召回率）**　2025-10-30 · 学员面试辅导 · 未知

作者说明素材来自学员遇到的问题。标题列出多智能体、向量库和 RAG 的两个指标。　规模依据为标题与简介未指明雇主。

考点　多智能体、向量库、检索准确率与召回率。

[视频页](https://www.bilibili.com/video/BV16zyhBAETx/) · 配套题 [`case-a23`](catalog.md#case-a23)

### B12

**面试官问Java+AI项目怎么做？从AI Agent设计到RAG知识库，再到langchain4j、LangGraph、LlamaIndex实战拆解！**　2026-06-30 · Java 与 Agent 面试题讲解 · 未知

简介把工具、上下文、检索和评估连起来。分集提供了 Java 票务助手、会话标识及多轮记忆的练习入口。　规模依据为培训课程未指明单一面试公司。

考点　Java 工具调用、会话隔离与持久化、流式响应、框架选型。

[视频页](https://www.bilibili.com/video/BV1FUKZ67EzL/) · 配套题 [`case-a02`](catalog.md#case-a02)、[`case-a29`](catalog.md#case-a29)、[`case-j16`](catalog.md#case-j16)、[`case-j27`](catalog.md#case-j27)

### B13

**滴滴一面录音复盘**　2025-04-11 · 后端面试录音复盘（通用场景） · 大厂

简介讨论顺序消息的失分点。分集可定位海量迁移、查最新订单和库存扣减等题。视频未标明开发语言。　规模依据为标题指明滴滴。

考点　订单分片、每用户最新订单 SQL、库存可用性、顺序消息。

[视频页](https://www.bilibili.com/video/BV1End2Y3EdW/) · 配套题 [`case-j23`](catalog.md#case-j23)

### B14

**真实面试录音分享｜Java开发携程一面面经**　2024-12-27 · Java 面试录音投稿（题目见观众评论） · 大厂

作者简介确认收到面试录音。公开视频评论提到两种数据结构的选择，并讨论了内存布局对表现的影响。　规模依据为标题指明携程。

考点　数组与链表、数据结构选型。

[视频页](https://www.bilibili.com/video/BV1jrCHYqEh1/) · 配套题 [`case-j22`](catalog.md#case-j22)

### B15

**真实面试记录｜Java后端 顺丰一面｜20分钟结束？｜问了非常典型常见的问题**　2025-07-04 · Java 面试录音分享（主题见观众评论） · 大厂

作者简介确认面试记录，未列题干。一条公开评论讨论消息触发关单与用户支付的竞争，适合作为场景练习。　规模依据为标题指明顺丰。

考点　支付与超时关单、订单状态、并发控制。

[视频页](https://www.bilibili.com/video/BV1DV3Ez1EvR/) · 配套题 [`case-j24`](catalog.md#case-j24)

### B16

**Java中小厂26届应届生真实面试录音，紧张刺激！**　2026-02-27 · 中小厂 Java 面试录音（主题见弹幕） · 中小厂

题目线索来自公开弹幕，约 05:17–05:24 讨论流式输出与 SSE，约 13:27 提到消息堆积。简介未列面试题。　规模依据为作者标题明确写中小厂，未公开具体规模。

考点　流式输出、消息堆积。

[视频页](https://www.bilibili.com/video/BV1oaASzxEY4/) · 配套题 [`case-j15`](catalog.md#case-j15)、[`case-j25`](catalog.md#case-j25)、[`case-j27`](catalog.md#case-j27)

### B17

**26届Java小厂真实面试录音，10分钟纯八股拷打，适合巩固基础！紧张刺激！！（offer已发）**　2026-03-24 · 小厂 Java 面试录音（作者自述） · 小厂

创作者在简介回顾本人线下面试和基础问答。页面未披露具体题目，可用作约十分钟的盲听自测。　规模依据为作者标题明确写小厂，未公开公司名。

考点　Java 校招基础口试。

[视频页](https://www.bilibili.com/video/BV1YWXFBHEvt/)

### B18

**【Java项目场景题】这可能是目前B站讲的最好的Java面试场景题解析，结合项目实战，逼自己7天刷完，直接拿下Offer！！！**　2025-03-07 · Java 场景题讲解 · 未知

前几集分别设定批量导入、数据导出及接口大并发场景，给出了可用于项目练习的数据量。　规模依据为课程页面未指明单一雇主。

考点　批量导入死锁、大文件导出 OOM、接口容量、重复提交。

[视频页](https://www.bilibili.com/video/BV1w391YrECs/) · 配套题 [`case-j10`](catalog.md#case-j10)、[`case-j26`](catalog.md#case-j26)

### B19

**新版Java面试专题视频教程，java八股文面试全套真题+深度详解（含大厂高频面试真题）**　2023-04-18 · Java 面试专题课 · 未知

公开课程目录提供集合操作、内存可见性、消息顺序、限流与事务等独立分集，适合按弱项练习。　规模依据为黑马程序员专题课未指明单一雇主。

考点　集合源码、JMM 与 CAS、消息顺序、限流与分布式事务。

[视频页](https://www.bilibili.com/video/BV1yT411H7YK/) · 配套题 [`case-j01`](catalog.md#case-j01)、[`case-j11`](catalog.md#case-j11)、[`case-j22`](catalog.md#case-j22)、[`case-j25`](catalog.md#case-j25)

### B20

**与鱼皮大佬直播连麦模拟面试，26届应届生Java真实面试录音，紧张刺激！**　2026-03-06 · Java 模拟面试（本人连麦） · 未知

作者简介确认是模拟面试。约 15:49 与 17:55 的公开弹幕讨论乐观锁，约 29:26 提及消费失败和死信队列。　规模依据为创作者与鱼皮直播模拟面试。

考点　乐观锁、消息消费异常。

[视频页](https://www.bilibili.com/video/BV1cPPszaEkF/) · 配套题 [`case-j24`](catalog.md#case-j24)

## 小红书

### X01

**“基础知识不扎实”的 Agent 面评（归档标题）**　原帖日期未核实 · 二手归档（带分享短链） · 未知

提问从多个 Agent 的任务队列追到重复领取，又从 RAG 评测集追到排名指标的计算。 公开归档有题目摘要，短链本次跳到登录页。　规模依据为归档未指明面试公司。

考点　并发领任务、幂等、写冲突、MRR、工具失败状态。

[笔记定位](https://xhslink.cn/o/9263zmd2LIO) · [可读归档](https://bubblevan.github.io/career/interview/2026-09-sources/) · 配套题 [`case-a19`](catalog.md#case-a19)、[`case-a23`](catalog.md#case-a23)

### X02

**字节 AI 应用日常实习二面（归档标题）**　原帖日期未核实 · 二手归档（带分享短链） · 大厂

问过互斥失败时如何处理缓存重建，也追问长会话摘要及子 Agent 如何共享状态。 公开归档有题目摘要，短链本次跳到登录页。　规模依据为归档标题标注字节跳动。

考点　MySQL 行锁、缓存击穿、长期记忆、消息队列。

[笔记定位](https://xhslink.cn/o/8Po9hYxpCJG) · [可读归档](https://bubblevan.github.io/career/interview/2026-09-sources/) · 配套题 [`case-a06`](catalog.md#case-a06)、[`case-j06`](catalog.md#case-j06)、[`case-j17`](catalog.md#case-j17)

### X03

**字节 AI 应用日常实习一面（归档标题）**　原帖日期未核实 · 二手归档（带分享短链） · 大厂

项目复盘涉及上游请求缺失时的处理、调度触发点及一题数组交换。 公开归档有题目摘要，短链本次跳到登录页。　规模依据为归档标题标注字节跳动。

考点　任务触发、链路完整性、Harness、进程与线程。

[笔记定位](https://xhslink.cn/o/2CiQSocZDRv) · [可读归档](https://bubblevan.github.io/career/interview/2026-09-sources/)

### X04

**大模型应用开发面试都问些什么？**　2026-03-21 · 二手归档（作者自述，多场） · 中小厂

作者回顾自己投递中小企业时遇到的项目追问，区分效果、成本、稳定性和延迟。 本次依据带笔记 ID 和日期的节选。　规模依据为归档节选保留作者描述的中小厂面试体验，未披露具体公司或人数。

考点　RAG 评估、线上排错、状态与工具、需求拆解。

[笔记定位](https://www.xiaohongshu.com/explore/69bdfe5c0000000022003c39) · [可读归档](https://holynova.github.io/ai-agent-interview-report/xiaohongshu-ai-agent-interview-report.html#:~:text=%E5%A4%A7%E6%A8%A1%E5%9E%8B%E5%BA%94%E7%94%A8%E5%BC%80%E5%8F%91%E9%9D%A2%E8%AF%95%E9%83%BD%E9%97%AE%E4%BA%9B%E4%BB%80%E4%B9%88%EF%BC%9F) · 配套题 [`case-a07`](catalog.md#case-a07)、[`case-a17`](catalog.md#case-a17)

### X05

**字节跳动ai应用开发一面已过**　2026-07-02 · 二手归档（作者自述） · 大厂

记录把 Java 线程池原理追到重新设计，还问了模型调用超时和 Token 消耗异常。 本次依据带笔记 ID 和日期的节选。　规模依据为笔记标题指明所面公司。

考点　Java 线程池、类加载、MySQL 三类日志、工具超时、Token 排查。

[笔记定位](https://www.xiaohongshu.com/explore/6a4631320000000007029754) · [可读归档](https://holynova.github.io/ai-agent-interview-report/xiaohongshu-ai-agent-interview-report.html#:~:text=%E5%AD%97%E8%8A%82%E8%B7%B3%E5%8A%A8ai%E5%BA%94%E7%94%A8%E5%BC%80%E5%8F%91%E4%B8%80%E9%9D%A2%E5%B7%B2%E8%BF%87) · 配套题 [`case-a12`](catalog.md#case-a12)、[`case-j02`](catalog.md#case-j02)

### X06

**字节ai全栈面经**　2026-05-26 · 二手归档（作者自述，两轮） · 大厂

首轮有索引如何验证，次轮从实习项目的评论树追到上下文，再转交易隔离和慢查询。 本次依据带笔记 ID 和日期的节选。　规模依据为笔记标题指明所面公司。

考点　EXPLAIN、隔离级别、缓存异常、评论树上下文。

[笔记定位](https://www.xiaohongshu.com/explore/6a15646a000000003601bc95) · [可读归档](https://holynova.github.io/ai-agent-interview-report/xiaohongshu-ai-agent-interview-report.html#:~:text=%E5%AD%97%E8%8A%82ai%E5%85%A8%E6%A0%88%E9%9D%A2%E7%BB%8F) · 配套题 [`case-a21`](catalog.md#case-a21)、[`case-j05`](catalog.md#case-j05)

### X07

**第一次正式面试 多agent(未通过)**　2026-07-07 · 二手归档（作者自述） · 未知

作者写到意图模糊时被连续追问，随后面试官要求说明多个用户间的检索隔离。 本次依据带笔记 ID 和日期的节选。　规模依据为笔记未披露公司。

考点　意图澄清、任务下发、多租户向量检索。

[笔记定位](https://www.xiaohongshu.com/explore/6a4cc903000000001503ef59) · [可读归档](https://holynova.github.io/ai-agent-interview-report/xiaohongshu-ai-agent-interview-report.html#:~:text=%E7%AC%AC%E4%B8%80%E6%AC%A1%E6%AD%A3%E5%BC%8F%E9%9D%A2%E8%AF%95%20%E5%A4%9Aagent%28%E6%9C%AA%E9%80%9A%E8%BF%87%29) · 配套题 [`case-a13`](catalog.md#case-a13)、[`case-a20`](catalog.md#case-a20)

### X08

**淘天ai应用开发一面面经**　2026-04-20 · 二手归档（按笔记提取问题） · 大厂

同一笔记列出子任务分流、循环上限以及图编排中如何允许循环等连续问题。 本次依据带笔记 ID 和日期的节选。　规模依据为笔记标题指明所面公司。

考点　规划范式、循环退出、主从路由、图状态。

[笔记定位](https://www.xiaohongshu.com/explore/69e4fffd0000000021004d25) · [可读归档](https://holynova.github.io/ai-agent-interview-report/xiaohongshu-ai-agent-interview-report.html#:~:text=%E6%B7%98%E5%A4%A9ai%E5%BA%94%E7%94%A8%E5%BC%80%E5%8F%91%E4%B8%80%E9%9D%A2%E9%9D%A2%E7%BB%8F) · 配套题 [`case-a09`](catalog.md#case-a09)

### X09

**字节跳动Agent开发岗二面（贼难）**　2026-05-30 · 二手归档（按笔记提取问题） · 大厂

由主从与工作流的选型切入，追到首轮请求和补充请求的路由。 本次依据带笔记 ID 和日期的节选。　规模依据为笔记标题指明所面公司。

考点　LangGraph、自研编排、上下文、评估。

[笔记定位](https://www.xiaohongshu.com/explore/6a1ab93a0000000035029e6f) · [可读归档](https://holynova.github.io/ai-agent-interview-report/xiaohongshu-ai-agent-interview-report.html#:~:text=%E5%AD%97%E8%8A%82%E8%B7%B3%E5%8A%A8Agent%E5%BC%80%E5%8F%91%E5%B2%97%E4%BA%8C%E9%9D%A2%EF%BC%88%E8%B4%BC%E9%9A%BE%EF%BC%89)

### X10

**某大厂 AI 岗一面面经｜RAG + Agent 方向**　2026-06-07 · 二手归档（按笔记提取问题） · 大厂

在法律文本场景中，从分块保持语义到验证召回，再问工具失败和反思循环。 本次依据带笔记 ID 和日期的节选。　规模依据为笔记标题自称某大厂，具体公司未知。

考点　法律文档切块、召回测试集、基线、工具选择。

[笔记定位](https://www.xiaohongshu.com/explore/6a25011e000000002202d74f) · [可读归档](https://holynova.github.io/ai-agent-interview-report/xiaohongshu-ai-agent-interview-report.html#:~:text=%E6%9F%90%E5%A4%A7%E5%8E%82%20AI%20%E5%B2%97%E4%B8%80%E9%9D%A2%E9%9D%A2%E7%BB%8F%EF%BD%9CRAG%20%2B%20Agent%20%E6%96%B9%E5%90%91) · 配套题 [`case-a05`](catalog.md#case-a05)

### X11

**阿里云AI全栈开发面经分享**　2026-07-05 · 二手归档（作者自述，三轮） · 大厂

作者用三轮项目复盘说明面试官如何追问业务条件和数据指标的定义。 本次依据带笔记 ID 和日期的节选。　规模依据为笔记标题指明所面公司。

考点　项目难点、业务优化、效果指标。

[笔记定位](https://www.xiaohongshu.com/explore/6a4a2a25000000001101a9e3) · [可读归档](https://holynova.github.io/ai-agent-interview-report/xiaohongshu-ai-agent-interview-report.html#:~:text=%E9%98%BF%E9%87%8C%E4%BA%91AI%E5%85%A8%E6%A0%88%E5%BC%80%E5%8F%91%E9%9D%A2%E7%BB%8F%E5%88%86%E4%BA%AB) · 配套题 [`case-a16`](catalog.md#case-a16)

### X12

**字节AI Agent全栈开发一面（贼难）**　2026-07-09 · 二手归档（按笔记提取问题） · 大厂

记录把 RAG 项目拆为加载、切分和检索，随后追问漏召的处理及重排位置。 本次依据带笔记 ID 和日期的节选。　规模依据为笔记标题指明所面公司。

考点　漏召、重排、规划、评估指标。

[笔记定位](https://www.xiaohongshu.com/explore/6a4f1bb60000000006035103) · [可读归档](https://holynova.github.io/ai-agent-interview-report/xiaohongshu-ai-agent-interview-report.html#:~:text=%E5%AD%97%E8%8A%82AI%20Agent%E5%85%A8%E6%A0%88%E5%BC%80%E5%8F%91%E4%B8%80%E9%9D%A2%EF%BC%88%E8%B4%BC%E9%9A%BE%EF%BC%89) · 配套题 [`case-a04`](catalog.md#case-a04)

### X13

**小红书 AI Agent开发一面**　2026-04-05 · 二手归档（面经整理账号） · 大厂

以商品查询为案例，要求解释先查工具后检索资料的顺序，以及为何回答仍出现被排除的商品。 本次依据带笔记 ID 和日期的节选。　规模依据为笔记标题指明所面公司。

考点　商品检索、工具编排、轮次限制、响应时延。

[笔记定位](https://www.xiaohongshu.com/explore/69d214f10000000023004de5) · [可读归档](https://holynova.github.io/ai-agent-interview-report/xiaohongshu-ai-agent-interview-report.html#:~:text=%E5%B0%8F%E7%BA%A2%E4%B9%A6%20AI%20Agent%E5%BC%80%E5%8F%91%E4%B8%80%E9%9D%A2)

### X14

**小红书AI全栈开发面经**　2026-07-06 · 二手归档（按笔记提取问题） · 大厂

问题从流量骤增后错误率监控延伸到降级回滚，还涉及模糊需求下的多端原型。 本次依据带笔记 ID 和日期的节选。　规模依据为笔记标题指明所面公司。

考点　服务降级、灰度回滚、模糊需求、全栈交付。

[笔记定位](https://www.xiaohongshu.com/explore/6a4b350a000000002201456e) · [可读归档](https://holynova.github.io/ai-agent-interview-report/xiaohongshu-ai-agent-interview-report.html#:~:text=%E5%B0%8F%E7%BA%A2%E4%B9%A6AI%E5%85%A8%E6%A0%88%E5%BC%80%E5%8F%91%E9%9D%A2%E7%BB%8F)

### X15

**淘天AI Agent一面 问麻了**　2026-06-29 · 二手索引（仅主题） · 大厂

索引给出的主题覆盖扫描文档与并行任务写入同一状态。 可核对笔记 ID，原帖正文与逐题问法待核。　规模依据为索引与标题标注公司为阿里/淘天。

考点　混合检索、OCR、并行状态、断点。

[笔记定位](https://www.xiaohongshu.com/explore/6a41d72b000000002100a51e) · [可读归档](https://github.com/Zchary1106/agent-interview-hub/blob/main/data/interviews.json#:~:text=xhs-taotian-agent-2026-06-29)

### X16

**腾讯ai应用一面面经**　2026-06-29 · 二手索引（仅主题） · 大厂

索引将运行轨迹和上下文传递关联到风控项目。 可核对笔记 ID，原帖正文与逐题问法待核。　规模依据为索引与标题标注公司为腾讯。

考点　运行追踪、多 Agent 上下文、风控项目。

[笔记定位](https://www.xiaohongshu.com/explore/6a4216040000000016027829) · [可读归档](https://github.com/Zchary1106/agent-interview-hub/blob/main/data/interviews.json#:~:text=xhs-tencent-ai-app-2026-06-29)

### X17

**美团 AI Agent开发 一面面经**　2026-06-18 · 二手索引（仅主题） · 大厂

索引将 PDF 跨页表格和工具参数异常列为这篇所涉主题。 可核对笔记 ID，原帖正文与逐题问法待核。　规模依据为索引与标题标注公司为美团。

考点　跨页表格、RAG 评估、工具参数。

[笔记定位](https://www.xiaohongshu.com/explore/6a33f73b00000000220157f1) · [可读归档](https://github.com/Zchary1106/agent-interview-hub/blob/main/data/interviews.json#:~:text=xhs-meituan-agent-2026-06-18)

### X18

**快手AI Agent开发实习生面经2026.6.12**　2026-06-12 · 二手索引（仅主题） · 大厂

索引给出单个与多个 Agent 的架构取舍、多模型接入及代码题等方向。 可核对笔记 ID，原帖正文与逐题问法待核。　规模依据为索引与标题标注公司为快手。

考点　多模型接口、ReAct、架构选择。

[笔记定位](https://www.xiaohongshu.com/explore/6a2bdd4e0000000016026052) · [可读归档](https://github.com/Zchary1106/agent-interview-hub/blob/main/data/interviews.json#:~:text=xhs-kuaishou-agent-intern-2026-06-12)

### X19

**百度 大模型应用开发 一面面经**　2026-03-28 · 二手索引（仅主题） · 大厂

索引把表格检索、语义缓存和会话摘要列为关联主题。 可核对笔记 ID，原帖正文与逐题问法待核。　规模依据为索引与标题标注公司为百度。

考点　长表格、语义缓存、会话记忆。

[笔记定位](https://www.xiaohongshu.com/explore/69c7613e000000002202790d) · [可读归档](https://github.com/Zchary1106/agent-interview-hub/blob/main/data/interviews.json#:~:text=xhs-baidu-llm-app-2026-03-28)

### X20

**Java秋招20-100小厂一面**　2026-08-19 · 二手归档（作者自述及图片 OCR） · 小厂

图文转录列有提交任务时两种线程池接口的差异，也提到 Spring 事务失效及对象内存布局。　规模依据为笔记标题自称小厂，并带有 20–100 的规模区间，未给统计口径。

考点　线程池提交方式、JVM 对象布局、事务失效。

[笔记定位](https://www.xiaohongshu.com/explore/6a85c2430000000028004892) · [可读归档](https://github.com/kaguranananana/Trivae/blob/5bfaf01c935fd6d933760c105465cc6ab6ea81f3/data/interview_raw/Java%E5%90%8E%E7%AB%AF%E5%B2%97%E4%BD%8D%E9%9D%A2%E7%BB%8F%E5%90%88%E9%9B%86_2025-08-21%E8%87%B32026-08-21.md#:~:text=Java%E7%A7%8B%E6%8B%9B20-100%E5%B0%8F%E5%8E%82%E4%B8%80%E9%9D%A2) · 配套题 [`case-j04`](catalog.md#case-j04)

### X21

**前段时间面的两家java凉经**　2026-03-10 · 二手归档（作者自述及图片 OCR） · 小厂（其中一场）

两场合在一篇。南京场从 SQL 多表连接追到索引失效，又问为什么不能在进程内直接完成队列中的工作。　规模依据为图片第一部分写明南京小厂，另一家规模未知。

考点　SQL 多表连接、索引选择、消息队列。

[笔记定位](https://www.xiaohongshu.com/explore/69afe823000000001d027136) · [可读归档](https://github.com/kaguranananana/Trivae/blob/5bfaf01c935fd6d933760c105465cc6ab6ea81f3/data/interview_raw/Java%E5%90%8E%E7%AB%AF%E5%B2%97%E4%BD%8D%E9%9D%A2%E7%BB%8F%E5%90%88%E9%9B%86_2025-08-21%E8%87%B32026-08-21.md#:~:text=%E5%89%8D%E6%AE%B5%E6%97%B6%E9%97%B4%E9%9D%A2%E7%9A%84%E4%B8%A4%E5%AE%B6java%E5%87%89%E7%BB%8F) · 配套题 [`case-j05`](catalog.md#case-j05)

### X22

**初创agent开发面经记录**　面试记录 2026-03-27（图中日期） · 二手归档（作者自述及图片转录） · 初创

正文转录将项目职责追到状态传递、流式实现与语言选型，随后出了大列表定期清理变慢的场景题。　规模依据为标题和归档图片都标为初创。

考点　双路召回、流式输出、LangChain4j、ArrayList 性能。

[笔记定位](https://www.xiaohongshu.com/explore/69c64015000000002102cf0c) · [可读归档](https://github.com/soft-zihan/ai-agent-roadmap/blob/d3e18e8d30ab2c142871f37882c01137d023921b/99-%E7%BD%91%E7%BB%9C%E8%B5%84%E6%BA%90%E6%94%B6%E9%9B%86/%E5%B0%8F%E7%BA%A2%E4%B9%A6/LangGraph%E6%99%BA%E8%83%BD%E4%BD%93%E4%B8%8E%E8%AE%B0%E5%BF%86%E7%AE%A1%E7%90%86/Agent%E9%9D%A2%E7%BB%8F/095-%E5%88%9D%E5%88%9Bagent%E5%BC%80%E5%8F%91%E9%9D%A2%E7%BB%8F%E8%AE%B0%E5%BD%95.md) · 配套题 [`case-a04`](catalog.md#case-a04)、[`case-j22`](catalog.md#case-j22)

### X23

**小厂agent面经**　原帖日期未核实 · 二手归档（作者自述及图片转录） · 小厂

正文转录先问两个模型后端的请求与错误如何统一，再追到压缩后信息损失、过时记忆如何发现和修改。　规模依据为帖子标题和图片封面均标明小厂。

考点　模型适配、上下文压缩评测、记忆纠错、断点恢复。

[笔记定位](https://www.xiaohongshu.com/explore/6a4b84c10000000021016abd) · [可读归档](https://github.com/soft-zihan/ai-agent-roadmap/blob/d3e18e8d30ab2c142871f37882c01137d023921b/99-%E7%BD%91%E7%BB%9C%E8%B5%84%E6%BA%90%E6%94%B6%E9%9B%86/%E5%B0%8F%E7%BA%A2%E4%B9%A6/LangGraph%E6%99%BA%E8%83%BD%E4%BD%93%E4%B8%8E%E8%AE%B0%E5%BF%86%E7%AE%A1%E7%90%86/Agent%E9%9D%A2%E7%BB%8F/105-%E5%B0%8F%E5%8E%82agent%E9%9D%A2%E7%BB%8F.md) · 配套题 [`case-a06`](catalog.md#case-a06)、[`case-a08`](catalog.md#case-a08)

### X24

**java后端开发面经**　2026-08-13 · 二手归档（作者自述及图片 OCR） · 未知

作者称两名面试官轮流提问，图文转录还问了索引失效和数据保存异常的排查。　规模依据为仅自报为上市公司，未指明名称和员工规模。

考点　Spring Boot 启动、SQL 分组、保存失败排查。

[笔记定位](https://www.xiaohongshu.com/explore/6a7db74a0000000005030d95) · [可读归档](https://github.com/kaguranananana/Trivae/blob/5bfaf01c935fd6d933760c105465cc6ab6ea81f3/data/interview_raw/Java%E5%90%8E%E7%AB%AF%E5%B2%97%E4%BD%8D%E9%9D%A2%E7%BB%8F%E5%90%88%E9%9B%86_2025-08-21%E8%87%B32026-08-21.md#:~:text=java%E5%90%8E%E7%AB%AF%E5%BC%80%E5%8F%91%E9%9D%A2%E7%BB%8F)

### X25

**快手java后端一面(oc版😼)**　2026-04-06 · 二手归档（作者自述） · 大厂

从线程池参数如何选，到支付与关单冲突、异步消费者滞后，均有项目场景。　规模依据为笔记标题标注公司。

考点　支付关单竞争、消息积压、线程池参数。

[笔记定位](https://www.xiaohongshu.com/explore/69d388370000000023025860) · [可读归档](https://github.com/kaguranananana/Trivae/blob/5bfaf01c935fd6d933760c105465cc6ab6ea81f3/data/interview_raw/Java%E5%90%8E%E7%AB%AF%E5%B2%97%E4%BD%8D%E9%9D%A2%E7%BB%8F%E5%90%88%E9%9B%86_2025-08-21%E8%87%B32026-08-21.md#:~:text=%E5%BF%AB%E6%89%8Bjava%E5%90%8E%E7%AB%AF%E4%B8%80%E9%9D%A2%28oc%E7%89%88%F0%9F%98%BC%29) · 配套题 [`case-j24`](catalog.md#case-j24)、[`case-j25`](catalog.md#case-j25)

### X26

**秋招面经-淘天-研发工程师JAVA**　2025-09-21 · 二手归档（分轮文字） · 大厂

记录沿分布式锁连续追问锁过期和节点故障的影响，另有索引设计与图片检索。　规模依据为笔记标题标注公司。

考点　Redis 锁租期、节点故障、图片检索。

[笔记定位](https://www.xiaohongshu.com/explore/68cf72690000000013029d1b) · [可读归档](https://github.com/kaguranananana/Trivae/blob/5bfaf01c935fd6d933760c105465cc6ab6ea81f3/data/interview_raw/Java%E5%90%8E%E7%AB%AF%E5%B2%97%E4%BD%8D%E9%9D%A2%E7%BB%8F%E5%90%88%E9%9B%86_2025-08-21%E8%87%B32026-08-21.md#:~:text=%E7%A7%8B%E6%8B%9B%E9%9D%A2%E7%BB%8F-%E6%B7%98%E5%A4%A9-%E7%A0%94%E5%8F%91%E5%B7%A5%E7%A8%8B%E5%B8%88JAVA) · 配套题 [`case-j09`](catalog.md#case-j09)

### X27

**小红书后端一面**　2025-08-25 · 二手归档（作者自述及图片 OCR） · 大厂

图片转录把线程池追到队列与拒绝策略的选择，又问为什么数据库本身加锁仍需考虑超卖。　规模依据为笔记标题标注公司。

考点　线程池拒绝、队列选择、扣减库存。

[笔记定位](https://www.xiaohongshu.com/explore/68ac4e94000000001c032a33) · [可读归档](https://github.com/kaguranananana/Trivae/blob/5bfaf01c935fd6d933760c105465cc6ab6ea81f3/data/interview_raw/Java%E5%90%8E%E7%AB%AF%E5%B2%97%E4%BD%8D%E9%9D%A2%E7%BB%8F%E5%90%88%E9%9B%86_2025-08-21%E8%87%B32026-08-21.md#:~:text=%E5%B0%8F%E7%BA%A2%E4%B9%A6%E5%90%8E%E7%AB%AF%E4%B8%80%E9%9D%A2) · 配套题 [`case-j02`](catalog.md#case-j02)、[`case-j06`](catalog.md#case-j06)

### X28

**字节后端(ai全栈)，一面全问Java**　2026-05-18 · 二手归档（作者自述） · 大厂

全栈岗位中的 Java 追问从自增与锁，到堆分代和对象何时可回收。　规模依据为笔记标题标注公司。

考点　AtomicLong、线程状态、GC Roots。

[笔记定位](https://www.xiaohongshu.com/explore/6a0a100a000000003501c059) · [可读归档](https://github.com/kaguranananana/Trivae/blob/5bfaf01c935fd6d933760c105465cc6ab6ea81f3/data/interview_raw/Java%E5%90%8E%E7%AB%AF%E5%B2%97%E4%BD%8D%E9%9D%A2%E7%BB%8F%E5%90%88%E9%9B%86_2025-08-21%E8%87%B32026-08-21.md#:~:text=%E5%AD%97%E8%8A%82%E5%90%8E%E7%AB%AF%28ai%E5%85%A8%E6%A0%88%29%EF%BC%8C%E4%B8%80%E9%9D%A2%E5%85%A8%E9%97%AEJava) · 配套题 [`case-j01`](catalog.md#case-j01)、[`case-j10`](catalog.md#case-j10)

### X29

**得物 人工面Java后端面经**　2026-05-09（归档标注，日期性质未明） · 二手归档（带原笔记 ID 的题目整理） · 未知

归档把优惠券从领取追到核销和失败补偿，并问为何选择异步消息。　规模依据为笔记标为得物；该资料未给公司规模。

考点　重复领券、重复核销、压测瓶颈、死信补偿。

[笔记定位](https://www.xiaohongshu.com/explore/6a02d830000000000602070b) · [可读归档](https://github.com/zavoryn/java-notes/blob/f315b351cb1970442afcff9daa351844b0b60d17/%E5%85%AB%E8%82%A1/%E5%9B%BE%E7%89%87/%E9%9D%A2%E7%BB%8F/%E5%BE%97%E7%89%A9/%E5%BE%97%E7%89%A9_%E4%BA%BA%E5%B7%A5%E9%9D%A2Java%E5%90%8E%E7%AB%AF_2026-05-09.md)

### X30

**蚂蚁 Java 后端开发一二面面经**　2026-04-01（归档标注，日期性质未明） · 二手归档（带原笔记 ID 的题目整理） · 大厂

可见部分由删除缓存失败追到负责发布补偿消息的组件，再追问没有消息队列时的备选。归档注明前段图片缺题。　规模依据为题目归档和原帖定位对应所列公司。

考点　数据库与缓存、更新顺序、Kafka 补偿。

[笔记定位](https://www.xiaohongshu.com/explore/69cccf70000000001d021e0a) · [可读归档](https://github.com/zavoryn/java-notes/blob/f315b351cb1970442afcff9daa351844b0b60d17/%E5%85%AB%E8%82%A1/%E5%9B%BE%E7%89%87/%E9%9D%A2%E7%BB%8F/%E8%9A%82%E8%9A%81/%E8%9A%82%E8%9A%81_Java%E5%90%8E%E7%AB%AF%E5%BC%80%E5%8F%91%E4%B8%80%E4%BA%8C%E9%9D%A2_2026-04-01.md) · 配套题 [`case-j07`](catalog.md#case-j07)、[`case-j08`](catalog.md#case-j08)

### X31

**携程 Java 后端一二面面经**　2026 年（两份归档分别标注 04-01 和 05 月） · 二手归档（带原笔记 ID 的题目整理） · 大厂

归档按轮次列出缓存持久化、分页查询的索引分析及 GC 等问题。　规模依据为题目归档和原帖定位对应所列公司。

考点　ThreadLocal、Redis 持久化、GC、MVCC。

[笔记定位](https://www.xiaohongshu.com/explore/69ccd0c5000000001a02798e) · [可读归档](https://github.com/zavoryn/java-notes/blob/f315b351cb1970442afcff9daa351844b0b60d17/%E5%85%AB%E8%82%A1/%E5%9B%BE%E7%89%87/%E9%9D%A2%E7%BB%8F/%E6%90%BA%E7%A8%8B/%E6%90%BA%E7%A8%8B_Java%E5%90%8E%E7%AB%AF%E4%B8%80%E4%BA%8C%E9%9D%A2_2026-05.md) · 配套题 [`case-j21`](catalog.md#case-j21)、[`case-j29`](catalog.md#case-j29)

### X32

**字节 Java后端开发一面面经**　2026-04-08（归档标注，日期性质未明） · 二手归档（带原笔记 ID 的题目整理） · 大厂

归档记录项目中的榜单被追问到数仓延迟、版本判断和故障降级。　规模依据为题目归档和原帖定位对应所列公司。

考点　排行榜、新鲜度、版本号、联合索引。

[笔记定位](https://www.xiaohongshu.com/explore/69d9d1fe00000000230165d5) · [可读归档](https://github.com/zavoryn/java-notes/blob/f315b351cb1970442afcff9daa351844b0b60d17/%E5%85%AB%E8%82%A1/%E5%9B%BE%E7%89%87/%E9%9D%A2%E7%BB%8F/%E5%AD%97%E8%8A%82/%E5%AD%97%E8%8A%82_Java%E5%90%8E%E7%AB%AF%E5%BC%80%E5%8F%91%E4%B8%80%E9%9D%A2_2026-04-08.md)
