from daos.mysql_db import mysqldb_zabbix
from utils.utils import waf
import time
import logging


# 配置日志
logger = logging.getLogger(__name__)
'''
CREATE TABLE `device` (
  `id` bigint NOT NULL AUTO_INCREMENT COMMENT 'ID自增',
  `gmt_create` datetime NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
  `gmt_update` datetime NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP COMMENT '更新时间',
  `hostname` varchar(128) COLLATE utf8mb4_general_ci NOT NULL COMMENT '主机名',
  `mgmt_ip` varchar(64) COLLATE utf8mb4_general_ci NOT NULL COMMENT '管理IP',
  `vendor` varchar(64) COLLATE utf8mb4_general_ci DEFAULT NULL COMMENT '厂商',
  `os_type` varchar(64) COLLATE utf8mb4_general_ci DEFAULT NULL COMMENT '系统类型',
  `os_version` varchar(128) COLLATE utf8mb4_general_ci DEFAULT NULL COMMENT '系统版本',
  `model` varchar(128) COLLATE utf8mb4_general_ci DEFAULT NULL COMMENT '型号',
  `zabbix_hostid` varchar(64) COLLATE utf8mb4_general_ci DEFAULT NULL COMMENT 'Zabbix Host ID',
  `online_status` varchar(32) COLLATE utf8mb4_general_ci DEFAULT NULL COMMENT '在线状态',
  `allow_config_push` tinyint NOT NULL DEFAULT '0' COMMENT '是否允许配置下发',
  PRIMARY KEY (`id`),
  UNIQUE KEY `uk_mgmt_ip` (`mgmt_ip`),
  KEY `idx_hostname` (`hostname`)
) ENGINE=InnoDB AUTO_INCREMENT=1283 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci COMMENT='设备表'

'''

class DeviceDB(mysqldb_zabbix):

    def getDeviceList(self, data):
        data = waf(data)
        conditions = []
        serach_reg_key = [
            {"key": "hostname_reg", "value": "hostname"},
            {"key": "ip_reg", "value": "mgmt_ip"},
        ]
        for key_item in serach_reg_key:
            if key_item["key"] in data.keys():
                conditions.append("{}".format(key_item["value"]) + " regexp '" + str(data[key_item["key"]]) + "'")

        serach_eq_key = ["alarm_type", "alarm_id", "status", "group_label"]
        for key in serach_eq_key:
            if key in data.keys():
                conditions.append("{}".format(key) + "='" + str(data[key]) + "'")

        sql = '''select hostname,mgmt_ip,vendor,os_type,os_version,model from device '''
        if len(conditions) > 0:
            sql = sql + " where " + " and ".join(conditions)


        proper = ["hostname", "mgmt_ip", "vendor", "os_type", "os_version", "model"]
        try:
            self.cursor.execute(sql)
            result1 = self.cursor.fetchall()
            results = []
            if len(result1) > 0:
                for i in result1:
                    result = {}
                    for num in range(len(proper)):
                        result[proper[num]] = i[num] if i[num] != None else ""
                    results.append(result)
                return results
            else:
                return []
        except Exception as err:
            logger.error("======AlarmDB getAlarmList error========\n{}".format(str(err)))
            return "failed"
        finally:
            self.cursor.close()
            self.conn.close()

