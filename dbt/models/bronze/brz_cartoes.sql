select
    item ->> 'id' as cartao_id,
    item ->> 'nome' as nome,
    item ->> 'vencimento_dia' as vencimento_dia_texto
from {{ ref('brz_estado_atual') }},
     jsonb_array_elements(payload -> 'cartoes') as item