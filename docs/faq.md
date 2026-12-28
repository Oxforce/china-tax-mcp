# 常见问题

### 海外开发者如何注册？

首次注册目前需要能够接收短信的中国大陆 `+86` 手机号。已开通账号的用户可按接入向导使用已核验的登录邮箱。仅有境外手机号的开发者可以先查看公开示例和 Skill 定义。[English guide](../README_EN.md) · [接入向导](https://chinataxmcp.caixiaoyun.com.cn/testing.html)

### WorkBuddy 里搜索什么？

进入连接器入口，完整搜索 **中国财税知识库 MCP**，启用后完成浏览器登录授权。[WorkBuddy 步骤](../examples/workbuddy.md)

### OAuth 和 API Key 如何选择？

支持浏览器授权的客户端只需服务名和远程地址。若客户端只支持 Bearer 鉴权，到财小云账户中心创建 MCP API Key，通过该客户端的私有凭据存储或支持的环境变量传入。出现未授权提示时，先核对服务地址、当前账号和授权状态，再尝试重新连接。[接入与凭据管理](https://my.caixiaoyun.com.cn/service/login/?next=%2Faccounts%2Fcredentials%2F&ch=mcpinstall)

### 接入 MCP 后必须安装 Skill 吗？

可以直接用自然语言查法规、核条款、校对引文。Skill 提供特定任务的查证步骤。实务总专家团与通用及专项单点方案二选一，考证任务可单独选考试专家团。[12 枚 Skill 与下载](../README.md#12-枚财税-skill)

### 为什么有些结果没有官方直链？

有些记录只保留了官方归档。此时可用题名、文号和发文机关回到对应部门网站核验。请勿把相似文件的链接填入待核项。需要复核具体业务时，一并确认业务日、主体身份、地区和法定条件。[溯源对照](../README.md#三组真实溯源对照)

### 免费体验到期，或一天额度用完后会怎样？

14 天体验为 100 次/日，到期转为 30 次/日的免费版，不自动扣费。One 会员和知识库终身版为 500 次/日，额度按北京时间次日零点恢复。在已接入的对话中可查询剩余额度。[套餐与授权](pricing-and-access.md) · [合理使用政策](https://chinataxmcp.caixiaoyun.com.cn/fair-use-2026-12-23-01.html)

### 发现错引或连接故障，应该发给谁？

公开法规问题请附题名、条号、业务日与官方出处。普通接入问题请注明客户端、版本及脱敏的错误现象。涉及账号、凭据或隐私时请通过邮件联系。[提交 Issue](https://github.com/Oxforce/china-tax-mcp/issues) · [安全问题报告方式](../SECURITY.md)
