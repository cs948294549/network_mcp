import pymysql
from configs.config import Config

mysql_cfg = Config.get("mysqldb_zabbix")

class mysqldb_zabbix:
    def __init__(self):
        self.conn = pymysql.connect(host=mysql_cfg["db_host"], user=mysql_cfg["db_user"],
                                    password=mysql_cfg["db_token"],
                                    port=mysql_cfg["db_port"],
                                    database="network_manager", charset="utf8")
        self.cursor = self.conn.cursor()

    def ping(self):
        self.conn.ping(reconnect=True)
        self.cursor = self.conn.cursor()