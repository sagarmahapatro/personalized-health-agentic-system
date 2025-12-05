python -m venv agenticenv
pip install -r agents\conversational_agent\requirements.txt
pip install -r agents\diagnostic_agent\requirements.txt

pip install -r agents\treatment_agent\requirements.txt  
pip install -r  agents\paa_agent\requirements.txt

pip install -r  orchestrator\requirements.txt

docker-compose up --build

docker-compose down 

docker rm -f $(docker ps -aq)


G21it%6&*