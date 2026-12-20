select
    chave as ano_mes,
    valor as renda_texto
from {{ ref('brz_estado_atual') }},
     jsonb_each_text(payload -> 'rendaPorMes') as t(chave, valor)