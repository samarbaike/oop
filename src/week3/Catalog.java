package week3;

import java.util.ArrayList;
import java.util.List;

public class Catalog {

    private List<ItemForSale> items;

    public Catalog() {
        this.items = new ArrayList();
    }

    public void addItem(ItemForSale item){
        if(item != null && !items.contains(item)){
            items.add(item);
        }
    }

    public void removeItem(ItemForSale item){
        items.remove(item);
    }

    public List<ItemForSale> getItems(){
        return new ArrayList<>(items);
    }
}
