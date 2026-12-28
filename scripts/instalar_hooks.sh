#!/bin/sh
# Instala o hook de pré-push deste repositório (verificação da camada antes de publicar).
# Hooks não viajam no clone: quem publica precisa rodar isto uma vez.
set -eu
topo=$(git rev-parse --show-toplevel)
cd "$topo"
cp scripts/hooks/pre-push .git/hooks/pre-push
chmod +x .git/hooks/pre-push
echo "instalado: $topo/.git/hooks/pre-push"
