cd /lod
ls -la
vi test.txt
mkdir test
sudo chown -R ansible:root .
mkdir test
ls
ls -la
rm -rf test
ls
pwd
ls -la
exit
ls
vi role_example.yml 
ls
vi ansible.cfg 
grep lod *
grep lod */*
grep lod */*/*
ls
vi inventory 
vi ansible.cfg 
ls
rm *.yml
rm -rf roles/
ls
rm ansible.cfg 
rm inventory 
ls
history
python --version
history
ansible --version
mkdir -p NetApp_RU_Reporting/{config,inventory,database,collectors,services,logs} && touch NetApp_RU_Reporting/config/settings.py NetApp_RU_Reporting/inventory/clusters.csv NetApp_RU_Reporting/database/{db.py,schema.sql} NetApp_RU_Reporting/collectors/{ssh_client.py,physical_capacity.py,object_storage.py,volume_count.py,cifs_count.py} NetApp_RU_Reporting/services/{collector_service.py,history_service.py} NetApp_RU_Reporting/requirements.txt NetApp_RU_Reporting/main.py
sudo apt update
sudo apt install postgresql postgresql-contrib -y
sudo systemctl enable postgresql
sudo systemctl start postgresql
sudo systemctl status postgresql
sudo -u postgres psql
psql -h localhost -U netappadmin -d netapp_ru
ls -ltr
cd NetApp_RU_Reporting/
python3 test_db.py 
ct test_db.py 
cat test_db.py 
pip3 install --upgrade pip
pip3 install sqlalchemy psycopg2-binary
cat 
python3 main.py 
pip3 install pandas
python3 main.py 
pip3 install paramiko
python3 main.py 
ssh admin@192.168.0.101
ssh admin@192.168.0.102
python3 main.py 
psql -h localhost -U netappadmin -d netapp_ru
python3 main.py 
psql -h localhost -U netappadmin -d netapp_ru
python3 main.py 
psql -h localhost -U netappadmin -d netapp_ru
python3 main.py 
psql -h localhost -U netappadmin -d netapp_ru
python3 main.py 
psql -h localhost -U netappadmin -d netapp_ru
python3 main.py 
psql -h localhost -U netappadmin -d netapp_ru
python3 main.py 
psql -h localhost -U netappadmin -d netapp_ru
python3 main.py 
psql -h localhost -U netappadmin -d netapp_ru
python3 main.py 
psql -h localhost -U netappadmin -d netapp_ru
python3 main.py 
psql -h localhost -U netappadmin -d netapp_ru
python3 main.py 
ifconfig
python3 main.py 
psql -h localhost -U netappadmin -d netapp_ru
sudo vi /etc/postgresql/14/main/postgresql.conf
sudo cat /etc/postgresql/14/main/postgresql.conf
ifconfig
sudo ufw allow 5432/tcp
sudo vi /etc/postgresql/14/main/pg_hba.conf
sudo cat /etc/postgresql/14/main/postgresql.conf
sudo vi /etc/postgresql/14/main/postgresql.conf
sudo systemctl restart postgresql
sudo -u postgres psql
sudo vi /etc/postgresql/14/main/postgresql.conf
sudo systemctl restart postgresql
cd NetApp_RU_Reporting/
ssh-keygen 
cat /home/ansible/.ssh/id_rsa.pub
ssh 192.168.0.101
ssh 192.168.0.102
ssh admin@192.168.0.102
cd NetApp_RU_Reporting/
psql -h localhost -U netappadmin -d netapp_ru
python3 main.py 
psql -h localhost -U netappadmin -d netapp_ru
python3 main.py 
psql -h localhost -U netappadmin -d netapp_ru
python3 main.py 
psql -h localhost -U netappadmin -d netapp_ru
python3 main.py 
psql -h localhost -U netappadmin -d netapp_r
cd ..
ls -ltr
sudo -u postgres psql
mkdir -p NetApp_Capacity_Reporting/{config,inventory,database,collectors,reports}
ls -ltr
cd NetApp_Capacity_Reporting/
touch main.py
touch inventory/clusters.csv
touch database/schema.sql
touch database/db.py
touch collectors/ssh_client.py
touch collectors/capacity_collector.py
touch config/settings.py
touch requirements.txt
ls -ltr
pip install -r requirements.txt
ssh 192.168.0.101
cd ..
psql -h localhost -U netappadmin -d netapp-reporting
exit
