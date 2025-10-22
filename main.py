import pandas as pd
import src.extract as e, src.load as l

#from src.transform import transform_customers, transform_sellers, transform_categories, transform_products, \
    #transform_orders, transform_items

#from src import wip_path, processed_path
pd.set_option("display.max.rows", None)
pd.set_option("display.max.columns", None)


if __name__ == "__main__":
    #customers_df = e.extract_csv("olistPW_2016_customers.csv")
    #customers_clean = transform_customers(customers_df)

    #sellers_df = e.extract_csv("olistPW_2016_sellers.csv")
    #sellers_clean = transform_sellers(sellers_df)

    #categories_df= e.extract_csv("olistPW_2016_categories.csv")
    #categories_clean = transform_categories(categories_df)

    #products_df= e.extract_csv("olistPW_2016_products.csv")
    #products_clean=transform_products(products_df)

    #orders_df = e.extract_csv("olistPW_2016_orders.csv")
    #orders_clean = transform_orders(orders_df)

    #items_df = e.extract_csv("olistPW_2016_items.csv")
    #items_clean = transform_items(items_df)

    #save_csv(customers_clean, wip_path, "olist_customers_wip")
    #save_csv(customers_clean, processed_path, "olist_customers_processed")
    #save_csv(sellers_clean,wip_path, "olist_sellers_wip")
    #save_csv(sellers_clean, processed_path, "olist_sellers_processed")
    #save_csv(categories_clean, wip_path, "olist_categories_wip")
    #save_csv(categories_clean, processed_path, "olist_categories_processed")
    #save_csv(products_clean, wip_path, "olist_products_wip")
    #save_csv(products_clean, processed_path, "olist_products_processed")
    #save_csv(orders_clean, wip_path, "olist_orders_wip")
    #save_csv(orders_clean, processed_path, "olist_orders_processed")
    #save_items(items_clean, wip_path, "olist_items_wip")
    #save_items(items_clean, processed_path, "olist_items_processed")


    file_name = ""
    path= ""
    while True:
        scelta = input("\nSeleziona l'opzione desiderata: "
                       "\n1 - visualizzare il contenuto di un file "
                       "\n2 - inserire i dati del file processati nel db "
                       "\n3 - inserire i dati in una singola tabella a partire dal file "
                       "\n4 - visualizzare il contenuto di una tabella del database "
                       "\nQ - esci dal programma \n").strip()

        try:
            if  scelta== "1":
                path = e.check_path()
                file_name= e.check_files(path)
                if file_name !="" and file_name is not None:
                    print(e.extract_csv(path,file_name,","))
            elif scelta == "2":
                l.etl_completa()
            elif scelta == "3":
                l.etl_singola()
            elif scelta == "4":
                l.select_tables()
            elif scelta == "Q":
                print ("Arrivederci")
                break
            else:
                raise ValueError
        except ValueError as ex:
            print("Opzione non valida")
