import numpy as np
def replenish(skus, review_period=7):
    orders=[]
    for sku in skus:
        inv=sku["on_hand"]+sku["on_order"]-sku["backorder"]
        mu=sku["daily_demand"]; sig=sku["demand_std"]; lt=sku["lead_time"]
        ss=1.645*sig*np.sqrt(lt+review_period)
        rop=mu*(lt+review_period)+ss
        max_inv=mu*(lt+2*review_period)+ss
        if inv<=rop:
            qty=round(max_inv-inv)
            orders.append({"sku":sku["name"],"current_inv":inv,"safety_stock":round(ss,0),
                          "reorder_point":round(rop,0),"order_qty":qty,"urgency":"high" if inv<mu*lt else "normal"})
    return orders
if __name__=="__main__":
    skus=[{"name":"SKU-A","on_hand":100,"on_order":0,"backorder":0,"daily_demand":20,"demand_std":5,"lead_time":5},
          {"name":"SKU-B","on_hand":500,"on_order":100,"backorder":10,"daily_demand":50,"demand_std":15,"lead_time":10},
          {"name":"SKU-C","on_hand":30,"on_order":0,"backorder":5,"daily_demand":8,"demand_std":3,"lead_time":7}]
    for o in replenish(skus): print(o)
