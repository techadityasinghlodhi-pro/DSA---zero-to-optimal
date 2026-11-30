#include <unordered_map>
#include <vector>

using namespace std;

class Cashier {
private:
    int n;
    double discountFactor;
    int customerCount = 0;
    unordered_map<int, int> priceMap;

public:
    Cashier(int n, int discount, const vector<int>& products, const vector<int>& prices) {
        this->n = n;
        this->discountFactor = (100.0 - discount) / 100.0;
        priceMap.reserve(products.size());
        for (size_t i = 0; i < products.size(); ++i) {
            priceMap[products[i]] = prices[i];
        }
    }

    double getBill(const vector<int>& product, const vector<int>& amount) {
        ++customerCount;
        long long subtotal = 0;
        for (size_t j = 0; j < product.size(); ++j) {
            subtotal += static_cast<long long>(priceMap[product[j]]) * amount[j];
        }

        double total = static_cast<double>(subtotal);
        if (customerCount % n == 0) {
            total *= discountFactor;
        }
        return total;
    }
};