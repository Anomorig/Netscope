# Netscope 
Netscope это моя первая утилита Cli, нацеленная на диагностику сети. 
Тут пока видно что она очень сыровата, но она будет улучшаться и расти)
предназначен пока только для linux (проверяется только на arch, а что там на других дистро не знаю)
Функции:
    пинг,айпи(внешний),мак адрес ,и локальный айпи.
Как запускать:

    netscope ip4
    netscope ping -a google.com
    help: netscope -h
`установка:

    git clone https://github.com/Anomorig/Netscope
    cd Netscope
    chmod +x Netscope.py 
    ln -sf /место/где/файлы/Netscope.py ~/.local/bin/netscope
    netscope -h`