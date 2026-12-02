# 选题与复练

从下表挑一题口答。练习时向陪练报完整题号，例如 `case-a08`。P0 适合先建立基础，P1 侧重项目应用，P2 侧重复杂边界。难度是编题时的判断。题卡中的场景、数字、分支和评分锚点均为原创训练材料。

想按岗位组卷，可从[四场 30 分钟自测](routes.md)进入。按公司类型选题，可在[面经资料索引](sources.md)中找“大厂”“小厂”或“初创”，每条资料列出关联题号。

## Agent 应用

| 题号 | 练习主题 | 优先级 | 相关面经与资料 |
| --- | --- | --- | --- |
| <a id="case-a01"></a>`case-a01` | **工作流与 Agent 选型**<br>售后助手要查物流、解释政策、必要时转人工。你会把哪一步的决策交给模型？ | P0 | [B01](sources.md#b01)、[N01](sources.md#n01) |
| <a id="case-a02"></a>`case-a02` | **工具调用与参数校验**<br>模型提出“修改收货地址”的工具请求。后端从收到请求到返回结果，怎样处理这一次调用？ | P0 | [N02](sources.md#n02)、[N07](sources.md#n07)、[B12](sources.md#b12) |
| <a id="case-a03"></a>`case-a03` | **工具超时与重复副作用**<br>退款工具执行到一半连接断开。编排层准备重试，你怎么决定下一步？ | P0 | [N11](sources.md#n11)、[N30](sources.md#n30) |
| <a id="case-a04"></a>`case-a04` | **混合检索与证据定位**<br>知识库能回答自然语言，但搜具体零件型号时经常找错文档。你如何定位首个出错环节？ | P0 | [N01](sources.md#n01)、[X12](sources.md#x12)、[X22](sources.md#x22) |
| <a id="case-a05"></a>`case-a05` | **文档切片与引用**<br>维修手册的操作步骤和例外条件被切到不同段落。你怎样调整索引，使答案能引用完整条件？ | P0 | [N02](sources.md#n02)、[N07](sources.md#n07)、[X10](sources.md#x10) |
| <a id="case-a06"></a>`case-a06` | **上下文与长期记忆**<br>一个连续使用数周的报销助手记住了已经作废的预算偏好。你怎么让它在下一轮采用有效信息？ | P0 | [N12](sources.md#n12)、[N14](sources.md#n14)、[X02](sources.md#x02)、[X23](sources.md#x23) |
| <a id="case-a07"></a>`case-a07` | **评测与故障归因**<br>客服 Agent 的工具调用准确率提高了，但实际解决的工单变少。你会怎样重新评测？ | P0 | [N08](sources.md#n08)、[N28](sources.md#n28)、[X04](sources.md#x04) |
| <a id="case-a08"></a>`case-a08` | **人工审批与断点恢复**<br>采购 Agent 在提交申请前等待主管批准，等待期间服务重启。你如何设计恢复过程？ | P0 | [N01](sources.md#n01)、[N03](sources.md#n03)、[N35](sources.md#n35)、[X23](sources.md#x23) |
| <a id="case-a09"></a>`case-a09` | **多 Agent 状态与终止**<br>调研 Agent 和写作 Agent 对同一个缺失字段互相退回任务。你怎样让任务可终止？ | P1 | [N16](sources.md#n16)、[X08](sources.md#x08) |
| <a id="case-a10"></a>`case-a10` | **MCP 工具适配**<br>团队把两个服务的工具都接入支持 MCP 的助手。新工具发布后，有些会话仍按旧参数调用。你怎么排查？ | P2 | [N06](sources.md#n06)、[B08](sources.md#b08) |
| <a id="case-a11"></a>`case-a11` | **工具返回过长与预算**<br>财务检索工具一次返回几万行。下一步既要算总额又要给出处，你如何在有限上下文内完成？ | P1 | [N01](sources.md#n01)、[N13](sources.md#n13) |
| <a id="case-a12"></a>`case-a12` | **延迟、成本与降级**<br>知识助手上线后月账单翻倍，用户又抱怨等待时间长。你怎么决定先改哪一段？ | P1 | [N13](sources.md#n13)、[N30](sources.md#n30)、[X05](sources.md#x05) |
| <a id="case-a13"></a>`case-a13` | **企业知识库权限**<br>两家客户共用一个知识库服务。某次答案引用了另一个客户的内部手册，你会怎样修复读取链路？ | P2 | [N09](sources.md#n09)、[N12](sources.md#n12)、[X07](sources.md#x07) |
| <a id="case-a14"></a>`case-a14` | **RAG 与结构化数据**<br>运营问“昨天成交额最高的三家门店”，知识库里还有一份门店经营制度。助手应该从哪里取答案？ | P0 | [B03](sources.md#b03)、[N09](sources.md#n09) |
| <a id="case-a15"></a>`case-a15` | **离线评测集与线上漂移**<br>你用团队手工挑选的 100 个问题调好了 Agent。上线后很多用户仍转人工。你怎么检验这 100 题是否代表用户？ | P1 | [B04](sources.md#b04)、[N04](sources.md#n04) |
| <a id="case-a16"></a>`case-a16` | **项目贡献与上线证据**<br>选一个你熟悉的 Agent 功能。面试官要判断其中哪一个改动是你亲手做的，你会拿什么证据讲？ | P0 | [N01](sources.md#n01)、[N27](sources.md#n27)、[X11](sources.md#x11) |
| <a id="case-a17"></a>`case-a17` | **小团队交付与验收**<br>两名工程师要在一周内交付第一版门店手册问答，运营每天都在改文档。你会怎么划定可验收的第一版？ | P1 | [N27](sources.md#n27)、[N28](sources.md#n28)、[X04](sources.md#x04) |
| <a id="case-a18"></a>`case-a18` | **提示版本与回归**<br>同一模型只换了系统提示，工具选择更准了，拒答却突然增多。你打算怎样发布这个改动？ | P1 | [N13](sources.md#n13)、[N08](sources.md#n08) |
| <a id="case-a19"></a>`case-a19` | **并发领取与任务所有权**<br>两个 Agent 实例同时领取同一张审核单。你打算怎样约束从“可领取”到“处理中”的转移？ | P1 | [X01](sources.md#x01) |
| <a id="case-a20"></a>`case-a20` | **模糊意图与澄清**<br>用户只说“把上次那份换掉”。助手能访问好几份报告。它接下来应当发出什么响应？ | P0 | [X07](sources.md#x07)、[N08](sources.md#n08) |
| <a id="case-a21"></a>`case-a21` | **多轮评论树上下文**<br>讨论区助手要回答“这条回复反驳的是谁”。帖子很长，评论还有嵌套。你会怎样选取上下文？ | P1 | [X06](sources.md#x06) |
| <a id="case-a22"></a>`case-a22` | **RAG 与微调的边界**<br>制度每周更新，但助手还常把客服工单分错类。你会分别怎样处理这两种错误？ | P1 | [B08](sources.md#b08)、[B03](sources.md#b03) |
| <a id="case-a23"></a>`case-a23` | **手算检索指标**<br>三条查询各有且仅有一个正确段落。它在前三个结果中的位置依次为第 1、第 3、未出现。这批查询的 MRR@3 是多少？ | P0 | [X01](sources.md#x01)、[B11](sources.md#b11) |
| <a id="case-a24"></a>`case-a24` | **ReAct 执行循环**<br>查件工具返回“订单号格式不正确”，Agent 连续三次发送相同参数。你会怎样改下一步决策？ | P0 | [N10](sources.md#n10)、[N16](sources.md#n16)、[B07](sources.md#b07) |
| <a id="case-a25"></a>`case-a25` | **索引增量更新**<br>产品手册只改了一页，重建索引时有些请求引用了新标题和旧段落。你会怎样发布这次更新？ | P1 | [N07](sources.md#n07)、[N11](sources.md#n11) |
| <a id="case-a26"></a>`case-a26` | **估值报告 Agent 的数据口径与可复算性**<br>设计一个帮助分析师起草估值说明的 Agent。财报表格、市场行情和企业公告来自三套系统。分析师质疑报告里的一个数，你要怎样让他复算它？ | P0 | [B03](sources.md#b03)、[B06](sources.md#b06) |
| <a id="case-a27"></a>`case-a27` | **初创团队的本地模型上线决策**<br>两人负责一个内部工具助手，原始工单只能在内网处理。候选模型的权重能装进现有一张显卡。你还要补哪些实验，才会同意让同事试用？ | P0 | [B05](sources.md#b05) |
| <a id="case-a28"></a>`case-a28` | **黄金答案的标注一致性**<br>两位评审给同一批 Agent 轨迹打分，分别认为其中 90% 和 72% 完成了任务。你要交付一批可用于验收的黄金样本，第一步怎么查分歧？ | P1 | [B04](sources.md#b04) |
| <a id="case-a29"></a>`case-a29` | **定位工具调用链上的慢请求**<br>用户反馈查一张票要等 15 秒。Java 服务调用模型，模型选择工具，再由独立工具服务查询余票。服务日志都说请求成功。你怎样找出时间花在哪里？ | P1 | [B08](sources.md#b08)、[B12](sources.md#b12) |
| <a id="case-a30"></a>`case-a30` | **图谱收益归因**<br>资料已经由业务专家清洗过，问答又加了一层知识图谱，离线准确率上升。研发负责人只给一周验证时间。你怎样判断下轮预算投在关系建模还是文档治理？ | P2 | [N01](sources.md#n01)、[N03](sources.md#n03) |
| <a id="case-a31"></a>`case-a31` | **问数口径与 SQL 验证**<br>运营问“上周哪个门店做得最好”。问数助手可以访问销售明细和退款明细。请从要说给用户的第一句话讲到执行查询，指出哪种情况应提前停止。 | P0 | [N09](sources.md#n09)、[N31](sources.md#n31) |
| <a id="case-a32"></a>`case-a32` | **推理服务的首字延迟**<br>知识助手更换长提示模板后，晚高峰要等更久才看到第一个字，输出开始后的速度基本稳定。你从请求入站开始怎么打点，如何决定先改提示、排队策略还是 GPU 配置？ | P2 | [N02](sources.md#n02)、[N29](sources.md#n29)、[N30](sources.md#n30) |
| <a id="case-a33"></a>`case-a33` | **异步工具回调**<br>用户要求 Agent 导出月报，导出工具很慢。等待时他又问了一个无关问题。随后完成事件到了两次。画出这两轮会话的消息和导出任务状态，说明每个事件由谁写入。 | P0 | [N30](sources.md#n30)、[N28](sources.md#n28)、[N11](sources.md#n11) |

## Java 后端

| 题号 | 练习主题 | 优先级 | 相关面经与资料 |
| --- | --- | --- | --- |
| <a id="case-j01"></a>`case-j01` | **Java 内存模型**<br>Java 21 中两个工作线程用一个 volatile int 统计已处理请求数，压测后计数偏小。你怎么解释？ | P0 | [N24](sources.md#n24)、[B19](sources.md#b19)、[X28](sources.md#x28) |
| <a id="case-j02"></a>`case-j02` | **线程池与背压**<br>Java 21，某服务把阻塞 RPC 提交到 ThreadPoolExecutor。流量尖峰时队列增长、下游延迟也增长，你怎样守住服务容量？ | P0 | [N19](sources.md#n19)、[N32](sources.md#n32)、[X05](sources.md#x05)、[X27](sources.md#x27) |
| <a id="case-j03"></a>`case-j03` | **CompletableFuture 超时**<br>Java 服务并发调用三个只读工具，整体必须在 800 毫秒内响应，其中一个调用经常卡住。你会怎样返回可用结果？ | P0 | [N18](sources.md#n18)、[N34](sources.md#n34) |
| <a id="case-j04"></a>`case-j04` | **Spring 事务边界**<br>采用 Spring 默认代理模式。批量导入方法在同一对象内调用带 @Transactional 的单行写入方法，一行失败后现象与预期不符。你先查哪条调用路径？ | P0 | [N23](sources.md#n23)、[N32](sources.md#n32)、[X20](sources.md#x20) |
| <a id="case-j05"></a>`case-j05` | **MySQL 联合索引**<br>MySQL 8.4 的工单表按租户、状态过滤，按创建时间倒序取最近 20 条。你怎样决定复合索引的列顺序？ | P0 | [N20](sources.md#n20)、[N32](sources.md#n32)、[X06](sources.md#x06)、[X21](sources.md#x21) |
| <a id="case-j06"></a>`case-j06` | **InnoDB 快照读与并发扣减**<br>MySQL 8.4 InnoDB 的 RR 事务中，两个请求都先查到余量 1，再申请最后一个名额。你怎样保证最多成功一次？ | P0 | [N24](sources.md#n24)、[N23](sources.md#n23)、[X02](sources.md#x02)、[X27](sources.md#x27) |
| <a id="case-j07"></a>`case-j07` | **Redis 与数据库一致性**<br>商品价格已在库中更新，读请求仍偶尔从 Redis 拿到旧价。请用一个并发时间线解释这种现象。 | P0 | [N17](sources.md#n17)、[N31](sources.md#n31)、[X30](sources.md#x30) |
| <a id="case-j08"></a>`case-j08` | **持久消息与本地事务**<br>创建订单成功后要发消息生成工单。数据库已经提交时进程崩了，怎样避免这条工单永久漏掉？ | P1 | [N18](sources.md#n18)、[N21](sources.md#n21)、[X30](sources.md#x30) |
| <a id="case-j09"></a>`case-j09` | **Redis 锁与租约**<br>生成月报的实例拿到 10 秒租约后发生长暂停，恢复时另一个实例已开始生成。你怎么保护最终结果？ | P2 | [N20](sources.md#n20)、[N22](sources.md#n22)、[X26](sources.md#x26) |
| <a id="case-j10"></a>`case-j10` | **JVM 内存与诊断**<br>Java 21 服务容器被杀，但堆图看起来还有余量。你会按什么顺序收集证据？ | P0 | [N25](sources.md#n25)、[B18](sources.md#b18)、[X28](sources.md#x28) |
| <a id="case-j11"></a>`case-j11` | **哈希集合与对象契约**<br>用一个可变的业务对象当 HashMap 的键。放入后改了一个字段，get 偶尔找不到。你会怎样确认根因？ | P0 | [N20](sources.md#n20)、[B19](sources.md#b19) |
| <a id="case-j12"></a>`case-j12` | **Java 21 虚拟线程与连接池**<br>使用 JDK 21 虚拟线程后，数据库连接池仍在高峰耗尽。你会怎样验证这次迁移的收益？ | P2 | [技术延伸 · JEP 444](https://openjdk.org/jeps/444) |
| <a id="case-j13"></a>`case-j13` | **编码：LRU 缓存**<br>用 Java 实现容量为正的 LRU 缓存，int 键和值，get 未命中返回 null，put 已有键算一次访问。给出平均 O(1) 的实现。 | P0 | [N02](sources.md#n02)、[N15](sources.md#n15) |
| <a id="case-j14"></a>`case-j14` | **编码：合并检索结果**<br>两个召回器各返回按分数降序的文档列表，已校准到同一分数尺度。用 Java 返回去重后的前 k 个文档 ID。并列时 ID 小者优先，每路输入也满足这一顺序。 | P1 | [N21](sources.md#n21)、[N23](sources.md#n23) |
| <a id="case-j15"></a>`case-j15` | **SSE 重连与服务端终态**<br>Java 接口用 SSE 推送 Agent 任务进度，浏览器断线重连后把“已提交”显示了两次。你怎么设计事件恢复？ | P1 | [N10](sources.md#n10)、[N35](sources.md#n35)、[B16](sources.md#b16) |
| <a id="case-j16"></a>`case-j16` | **Java 接入 Agent 工具**<br>在 Spring AI 1.0.x 服务里，模型要查当前用户的发票。你怎样把可信身份送到工具执行层？ | P1 | [N02](sources.md#n02)、[B12](sources.md#b12) |
| <a id="case-j17"></a>`case-j17` | **热点缓存重建**<br>畅销商品缓存刚过期，数千个 Java 请求同时访问，数据库突然变慢。你会怎样限制回源？ | P0 | [X02](sources.md#x02)、[N36](sources.md#n36) |
| <a id="case-j18"></a>`case-j18` | **Spring MVC 请求链**<br>Spring MVC 服务给上传接口配置了拦截器。生产上某些请求返回 400，却没有进入控制器方法体，你会怎样定位发生在哪一段？ | P0 | [N33](sources.md#n33) |
| <a id="case-j19"></a>`case-j19` | **MyBatis 读取边界**<br>同一个 Java 用例连续调用两次 MyBatis 查询，中间另一个事务更新了该行，第二次仍读到旧值。你怎样分辨缓存和数据库隔离的影响？ | P1 | [N33](sources.md#n33)、[N24](sources.md#n24) |
| <a id="case-j20"></a>`case-j20` | **AQS 与争用**<br>一个 Java 服务有很多线程等待同一把 ReentrantLock。你怎样向面试官解释线程为什么会进入等待，又如何获得继续执行的机会？ | P1 | [N21](sources.md#n21) |
| <a id="case-j21"></a>`case-j21` | **线程上下文与租户隔离**<br>请求线程把租户信息放进 ThreadLocal，再把任务提交给可复用线程池。线上偶尔记错审计租户，该从哪里排查？ | P1 | [N19](sources.md#n19)、[X31](sources.md#x31) |
| <a id="case-j22"></a>`case-j22` | **手写固定容量的事件缓冲区**<br>Java 服务只保留最近 k 条事件，按时间先后导出，写满后覆盖最旧的一条。请实现 append 和 snapshot，然后解释与每次从 ArrayList 头部删除相比，工作量差在哪。 | P1 | [B14](sources.md#b14)、[B19](sources.md#b19)、[X22](sources.md#x22) |
| <a id="case-j23"></a>`case-j23` | **给每个用户查最新一笔订单**<br>MySQL 8 的订单表有 user_id、order_id、created_at。请写 SQL 给一批指定用户各取最近一笔，并说明同一用户同一时刻有两笔时的规则。 | P0 | [B13](sources.md#b13) |
| <a id="case-j24"></a>`case-j24` | **支付回调与超时关单并发**<br>用户刚付完款，支付回调与超时关单消息同时到达。画出订单和支付的状态，说明 Java 消费者各执行什么，最终怎样发现并处理已扣款却已关闭的订单。 | P0 | [B15](sources.md#b15)、[B20](sources.md#b20)、[X25](sources.md#x25) |
| <a id="case-j25"></a>`case-j25` | **小团队的消费积压诊断**<br>午后监控显示积压 60 万条。生产速率 2,000 条/秒，当前成功消费速率 1,500 条/秒，两人值班。你先看哪三张图，怎样判断多久能追平？ | P0 | [B16](sources.md#b16)、[B19](sources.md#b19)、[X25](sources.md#x25) |
| <a id="case-j26"></a>`case-j26` | **大批量导出时定位堆内存增长**<br>运营要把百万条记录导出成表格。Java 服务写到一半 OOM，重启后给用户留了一个残缺文件。你怎样分别解决内存增长和文件交付？ | P1 | [B18](sources.md#b18) |
| <a id="case-j27"></a>`case-j27` | **手写 SSE 增量解码**<br>Java 客户端收到模型的 SSE 字节流，网络每次回调的大小随机。请写解码器或伪代码，把完整事件依次交给前端，并说明如何测试中文、换行和中途断开。 | P2 | [B12](sources.md#b12)、[B16](sources.md#b16) |
| <a id="case-j28"></a>`case-j28` | **Kafka 再均衡与顺序**<br>Java 消费者把订单状态写入 MySQL。某实例完成事务后还没提交 offset 就失去分区，另一实例读到了同一条。若同一订单又接到后续状态，你如何保证最终状态正确？ | P0 | [N22](sources.md#n22)、[N21](sources.md#n21) |
| <a id="case-j29"></a>`case-j29` | **Redis 崩溃恢复**<br>Java 服务将已接受订单保存在 MySQL，同时用 Redis 记录待处理的订单。机器断电后 Redis 比 MySQL 少了一段记录。怎么判断损失范围，恢复处理，并验证下一次恢复可达到目标？ | P0 | [X31](sources.md#x31) |
| <a id="case-j30"></a>`case-j30` | **类加载与插件卸载**<br>一个工具插件由独立的 ClassLoader 加载。更新插件后出现“同名接口无法转换”的异常，重复更新还使 Metaspace 持续增长。你会收集哪些证据，先改哪处边界？ | P2 | [N05](sources.md#n05)、[N25](sources.md#n25) |
| <a id="case-j31"></a>`case-j31` | **HTTP/2 并发与流式超时**<br>同一个网页向 Java 服务发起多条 SSE 任务流。流量高时部分请求排队，而且已连上的流也一起卡顿。如何确认请求用的是哪种协议，并把客户端排队、代理缓冲、网络丢包分开？ | P2 | [N15](sources.md#n15)、[N10](sources.md#n10)、[N35](sources.md#n35) |
| <a id="case-j32"></a>`case-j32` | **死锁与整笔事务重试**<br>两个结算任务都需要更新门店 A 和 B。事故记录显示，一个先改 A 再改 B，另一个顺序相反，数据库主动回滚了其中一笔。请复原等待图，并设计可验证的修复。 | P0 | [N19](sources.md#n19)、[N23](sources.md#n23)、[N31](sources.md#n31) |
| <a id="case-j33"></a>`case-j33` | **行列有序矩阵查找**<br>现场用 Java 写 boolean contains(int[][] a, int x)。输入为矩形整数矩阵，每行从左到右、每列从上到下非递减，允许重复。请先解释每次比较能排除哪些元素，再写代码。 | P1 | [N34](sources.md#n34) |

## 核对技术机制

讨论具体版本时可查看题卡的 `reading` 字段。以下资料用于核对实现和概念。

- [Agent 与工作流](https://www.anthropic.com/research/building-effective-agents)
- [Agent 评测](https://www.anthropic.com/research/demystifying-evals-for-ai-agents)
- [Spring AI 1.0 工具调用](https://docs.spring.io/spring-ai/reference/1.0/api/tools.html)
- [MCP 2025-06-18 工具协议](https://modelcontextprotocol.io/specification/2025-06-18/server/tools)
- [LangGraph 中断与恢复](https://docs.langchain.com/oss/python/langgraph/interrupts)
- [Elastic 排名融合](https://www.elastic.co/docs/reference/elasticsearch/rest-apis/reciprocal-rank-fusion)
- [RAG 论文](https://arxiv.org/abs/2005.11401)
- [LoRA 论文](https://arxiv.org/abs/2106.09685)
- [Java SE 21 内存模型](https://docs.oracle.com/javase/specs/jls/se21/html/jls-17.html)
- [JDK 21 ThreadPoolExecutor](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/concurrent/ThreadPoolExecutor.html)
- [JDK 21 CompletableFuture](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/concurrent/CompletableFuture.html)
- [Spring 声明式事务](https://docs.spring.io/spring-framework/reference/data-access/transaction/declarative/annotations.html)
- [MySQL 8.4 联合索引](https://dev.mysql.com/doc/refman/8.4/en/multiple-column-indexes.html)
- [InnoDB 一致性读](https://dev.mysql.com/doc/refman/8.4/en/innodb-consistent-read.html)
- [Redis 分布式锁](https://redis.io/docs/latest/develop/clients/patterns/distributed-locks/)
- [Kafka 消息交付语义](https://kafka.apache.org/41/design/design/)
- [JEP 444 虚拟线程](https://openjdk.org/jeps/444)
- [JDK 21 LinkedHashMap](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/LinkedHashMap.html)
- [HTML 标准 · Server-sent events](https://html.spec.whatwg.org/multipage/server-sent-events.html)
- [Spring MVC DispatcherServlet](https://docs.spring.io/spring-framework/reference/web/webmvc/mvc-servlet.html)
- [MyBatis 映射与缓存](https://mybatis.org/mybatis-3/sqlmap-xml.html)
- [JDK 21 AbstractQueuedSynchronizer](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/concurrent/locks/AbstractQueuedSynchronizer.html)
