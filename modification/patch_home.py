import re

file_path = r'd:\mall\shop\vue\src\views\front\Home.vue'
with open(file_path, 'r', encoding='utf-8') as f:
    code = f.read()

old_script = '''      timeGoods: [],
      salesGoods: []
    }
  },
  created() {
    this.loadType()
    this.loadCarousel()
    this.loadTimeGoods()
    this.loadSaleGoods()
  },
  methods: {
    loadCarousel(){'''
new_script = '''      timeGoods: [],
      salesGoods: [],
      recommendGoods: []
    }
  },
  created() {
    this.loadType()
    this.loadCarousel()
    this.loadTimeGoods()
    this.loadSaleGoods()
    this.loadRecommend()
  },
  methods: {
    loadRecommend() {
      this..get('/goods/recommend').then(res => {
        if (res.code === '200') {
          this.recommendGoods = res.data || [];
        }
      });
    },
    loadCarousel(){'''

old_template = '''                </div>
              </div>
            </el-card>
          </el-col>
        </el-row>
      </div>
    </div>
  </div>
</template>'''

new_template = '''                </div>
              </div>
            </el-card>
          </el-col>
        </el-row>
      </div>
    </div>

    <div style="margin-top: 40px">
      <div style="display: flex;justify-content: space-between;align-items: center; margin-bottom: 20px;">
        <div style="display: flex; align-items: center;">
          <div style="width: 5px; height: 20px; background-color: #ff6700; margin-right: 10px; border-radius: 2px;"></div>
          <h1 style="color:#333; font-size: 22px; font-weight: 600; margin: 0;">推荐商品</h1>
        </div>
        <div>
          <el-link href="/front/goods" :underline="false" style="font-size: 14px; color: #777;">查看更多 >></el-link>
        </div>
      </div>
      <div>
        <el-row :gutter="20">
          <el-col :span="6" v-for="(item,index) in recommendGoods.slice(0, 4)" :key="index" style="margin-bottom: 20px">
            <el-card :body-style="{ padding: '0px' }" class="product-card" @click.native="goPage('/front/goodsDetail?id=' + item.id)">
              <div class="img-wrapper">
                <img :src="item.cover" alt="" class="card-img">
              </div>
              <div style="padding: 16px">
                <div style="font-size: 15px; color: #333; font-weight: 500; display: -webkit-box; -webkit-box-orient: vertical; -webkit-line-clamp: 1; overflow: hidden; height: 20px;">
                  {{item.name}}
                </div>
                <div style="margin-top: 8px;font-size: 12px;color: #999;white-space: nowrap;overflow: hidden;text-overflow: ellipsis;">
                  {{item.descr}}
                </div>
                <div style="display: flex;justify-content: space-between;align-items: flex-end;margin-top: 15px">
                  <div style="font-size: 22px;color: #ff6700;font-weight: 700">
                    <span style="font-size: 14px; margin-right: 2px;">￥</span>{{item.price}}
                  </div>
                  <div style="font-size:12px;color: #999;">
                    已售 {{item.sales || 0}} 件
                  </div>
                </div>
              </div>
            </el-card>
          </el-col>
        </el-row>
      </div>
    </div>
  </div>
</template>'''

code = code.replace(old_script, new_script)
code = code.replace(old_template, new_template)

with open(file_path, 'w', encoding='utf-8') as f:
    f.write(code)

print("Home.vue updated!")
