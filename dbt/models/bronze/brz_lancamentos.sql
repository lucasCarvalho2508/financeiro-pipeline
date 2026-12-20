select
    item ->> 'id' as lancamento_id,
    item ->> 'data' as data_texto,
    item ->> 'descricao' as descricao,
    item ->> 'quem' as quem,
    item ->> 'cartao_id' as cartao_id,
    item ->> 'valor' as valor_texto,
    item ->> 'compra_id' as compra_id,
    item ->> 'parcela_numero' as parcela_numero_texto,
    item ->> 'parcela_total' as parcela_total_texto,
    item ->> 'valor_total_compra' as valor_total_compra_texto
from {{ ref('brz_estado_atual') }},
     jsonb_array_elements(payload -> 'lancamentos') as item