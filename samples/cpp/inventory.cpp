// Tiny inventory tracker: templates, lambdas, enums and the STL.
#include <algorithm>
#include <iostream>
#include <map>
#include <optional>
#include <string>
#include <vector>

#define LOW_STOCK_LIMIT 5

namespace shop {

enum class Category { Tools, Food, Toys };

struct Item {
    std::string name;
    Category category;
    int quantity;
    double price;
};

template <typename T>
class Inventory {
public:
    explicit Inventory(std::string owner) : owner_(std::move(owner)) {}

    void add(const T& item) { items_.push_back(item); }

    std::optional<T> find(const std::string& name) const {
        auto it = std::find_if(items_.begin(), items_.end(),
                               [&](const T& i) { return i.name == name; });
        if (it == items_.end()) return std::nullopt;
        return *it;
    }

    double totalValue() const {
        double total = 0.0;
        for (const auto& item : items_) {
            total += item.price * item.quantity;
        }
        return total;
    }

    std::vector<T> lowStock() const {
        std::vector<T> out;
        std::copy_if(items_.begin(), items_.end(), std::back_inserter(out),
                     [](const T& i) { return i.quantity < LOW_STOCK_LIMIT; });
        return out;
    }

private:
    std::string owner_;
    std::vector<T> items_;
};

}  // namespace shop

int main() {
    shop::Inventory<shop::Item> inv{"Main Street"};
    inv.add({"hammer", shop::Category::Tools, 12, 14.99});
    inv.add({"coffee", shop::Category::Food, 3, 8.50});
    inv.add({"yo-yo", shop::Category::Toys, 40, 2.25});

    constexpr int kWidth = 10;
    std::cout << "Total value: $" << inv.totalValue() << '\n';

    for (const auto& item : inv.lowStock()) {
        std::cout << "Restock " << item.name << " (only " << item.quantity
                  << " left)" << std::string(kWidth, '.') << '\n';
    }

    if (auto found = inv.find("coffee")) {
        std::cout << "Found " << found->name << "\n";
    }
    return 0;
}
