import os

path = 'src/main/java/com/example/springboot/controller/GoodsController.java'

with open(path, 'r', encoding='utf-8') as f:
    text = f.read()

# remove last brace
text = text.rpartition('}')[0]

code = """
    /**
     * 毕设新增：推荐商品（前十的随机2个，加上其余里面的随机2个）
     */
    @GetMapping("/recommend")
    public Result recommend() {
        java.util.List<Goods> allGoods = goodsService.selectAll();
        if (allGoods == null || allGoods.isEmpty()) {
            return Result.success(new java.util.ArrayList<>());
        }
        allGoods.sort((a, b) -> {
            int s1 = a.getSales() == null ? 0 : a.getSales();
            int s2 = b.getSales() == null ? 0 : b.getSales();
            return s2 - s1; 
        });
        
        java.util.List<Goods> recommendList = new java.util.ArrayList<>();
        java.util.List<Goods> top10 = new java.util.ArrayList<>();
        for (int i = 0; i < Math.min(10, allGoods.size()); i++) {
            top10.add(allGoods.get(i));
        }
        
        java.util.Collections.shuffle(top10);
        for (int i = 0; i < Math.min(2, top10.size()); i++) {
            recommendList.add(top10.get(i));
        }
        
        java.util.List<Goods> restGoods = new java.util.ArrayList<>();
        for (Goods g : allGoods) {
            boolean alreadySelected = false;
            for (Goods selected : recommendList) {
                if (selected.getId() != null && selected.getId().equals(g.getId())) {
                    alreadySelected = true;
                    break;
                }
            }
            if (!alreadySelected) {
                restGoods.add(g);
            }
        }
        java.util.Collections.shuffle(restGoods);
        int remainingNeeded = 4 - recommendList.size();
        for (int i = 0; i < Math.min(remainingNeeded, restGoods.size()); i++) {
            recommendList.add(restGoods.get(i));
        }
        return Result.success(recommendList);
    }
}
"""

with open(path, 'w', encoding='utf-8') as f:
    f.write(text + code)
