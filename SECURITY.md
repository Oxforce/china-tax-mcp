# 安全问题报告

如发现凭据泄露、非预期的账户访问或隐私问题，请私下联系财小云。邮件标题可写“中国财税知识库 MCP 安全报告”，正文说明客户端及版本、发现时间、受影响的功能和脱敏后的现象。[info@caixiaoyun.com.cn](mailto:info@caixiaoyun.com.cn)

请勿在邮件、公开 Issue、截图或配置附件中发送 API Key、短信验证码、完整认证请求头、客户材料或个人身份信息。若凭据可能已经暴露，先进入账户中心撤销对应 Key 或断开 OAuth 客户端连接，再重新授权。[管理接入凭据](https://my.caixiaoyun.com.cn/service/login/?next=%2Faccounts%2Fcredentials%2F&ch=mcpinstall)

公开的文档纠错、客户端兼容问题和法规覆盖建议可通过 [GitHub Issues](https://github.com/Oxforce/china-tax-mcp/issues) 提交。

## 本地复查

在仓库根目录运行以下命令，可离线复查公开文件、发行清单、图片指纹和文档引用。任一检查失败时，脚本返回非零退出码。[审计脚本](scripts/audit_public_repo.py)

```sh
python3 -B scripts/audit_public_repo.py
```
