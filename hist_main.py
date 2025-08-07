
from .hist_functions import (
    extract_ht_old,
    extract_pvd,
    insert_chaneged_pvd,
    update_chaneged_ht,
    update_gelöschte_pvid,
    löschroutine_ht,
)
from .dm_functions import (
    extract_ht_new,
    etl_dim_kunde,
    extract_dims,
    update_fact_ht,
    insert_chaneged_in_fact,
    update_chaneged_in_fact,
    update_gelöschte_pvid_in_fact,
    set_gültig_bis_id,
    löschroutine_fact,
)


def historisation():
    df_HT = extract_ht_old()
    df_PVD =extract_pvd()
    insert_chaneged_pvd(df_PVD,df_HT)
    update_chaneged_ht()
    update_gelöschte_pvid(df_HT,df_PVD)
    löschroutine_ht()


def data_mart():
    df_ht_new=extract_ht_new()
    dim_kunde=etl_dim_kunde(df_ht_new)
    dim_ping, dim_tel, dim_entfadresse, dim_trassen=extract_dims()
    fact_ht=update_fact_ht(dim_ping,dim_tel,dim_entfadresse,dim_trassen,df_ht_new)
    insert_chaneged_in_fact(fact_ht)
    update_chaneged_in_fact()
    update_gelöschte_pvid_in_fact()
    set_gültig_bis_id()
    löschroutine_fact()


