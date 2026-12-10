def generate_report(totals, net_results, valid_count, invalid_count, prices, coin_id_map):
    with open("report.txt", "w") as file:
        line = "CRYPTO TRANSACTION REPORT\n"
        file.write(line)
        file.write(f"Valid transactions count: {valid_count}\n")
        file.write(f"Invalid transactions count: {invalid_count}\n")
        line = "=========================\n\n"
        file.write(line)

        for coin, values in totals.items():
            buy = values['buy']
            sell = values['sell']
            net = net_results[coin]
            file.write(f"{coin}\n")
            file.write(f" Total Bought: {buy}\n")
            file.write(f" Total Sold: {sell}\n")
            file.write(f" Net Amount: {net}\n")

            if prices is None:
                file.write(" Price unavailable\n")
            else:
                coin_id = coin_id_map.get(coin)
                current_price = prices.get(coin_id)
                if current_price is None:
                    file.write(" Price unavailable\n")
                else:
                    holdings_value = round(net * current_price, 2)
                    file.write(f" Current Price: ${current_price}\n")
                    file.write(f" Holdings Value: ${holdings_value}\n")
            file.write("\n")