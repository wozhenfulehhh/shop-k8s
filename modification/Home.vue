<template>
  <div class="homeContainer">
    <div class="carousel-margin">
      <div style="flex: 2;background-color: #606266;box-shadow: 0 2px 10px rgba(0, 0, 0, 0.05);height: 400px">
        <!-- 修改了这行：带上了分类的 ID 以便跳转到商品页时自动选中对应分类 -->
        <div v-for="(item,index) in types" :key="index" class="type-item" @click="goPage('/front/goods?selectedCategoryId=' + item.id)">
          <span>{{item.name}}</span>
          <i style="color: #fff;" class="el-icon-arrow-right"></i>
        </div>
      </div>
      <div style="flex: 8">
        <el-carousel height="400px" :interval="10000">
          <el-carousel-item v-for="item in carousels" :key="item.id">
            <!-- 修改了这行：把原来的跳转所有的商品页，改成了通过轮播图绑定的 goodsId 跳转某一件商品的详情 -->
            <img :src="item.cover" class="carousel-img"  @click="goPage('/front/goodsDetail?id=' + item.goodsId)" style="cursor: pointer">
          </el-carousel-item>
        </el-carousel>
      </div>
    </div>

    <div style="margin-top: 30px">
      <div style="display: flex;justify-content: space-between;align-items: center">
        <div style="border-left: 5px solid #ff6700;padding-left: 7px;color:#303133; font-size: 12px;">
          <h1>新品上架</h1>
        </div>
        <div>
          <el-link href="/front/goods" :underline="false">查看更多>></el-link>
        </div>
      </div>
      <div>
        <el-row :gutter="20">
          <el-col :span="6" v-for="(item,index) in timeGoods" :key="index" style="margin-top: 10px">
            <!-- 修改了这行：加上了 @click.native 原生点击事件，让卡片可以被点击并携带 id 跳转到详情页 -->
            <el-card :body-style="{ padding: '0px' }" class="card-item" @click.native="goPage('/front/goodsDetail?id=' + item.id)">
              <img :src="item.cover" alt="" style="width: 100%;height: 200px">
              <div style="padding: 10px">
                <div style="margin-top: 3px;font-size: 13px">
                  {{item.name}}
                </div>
                <div style="margin-top: 5px;font-size: 11px;color: #909399;white-space: nowrap;overflow: hidden;text-overflow: ellipsis;">
                  {{item.descr}}
                </div>
                <div style="display: flex;justify-content: space-between;align-items: center;margin-top: 10px">
                  <div style="font-size: 20px;color: #FFA500;font-weight: 600">
                    ￥{{item.price}}
                  </div>
                  <div style="font-size:11px;color: #909399;">
                    累计热销：{{item.sales}}
                  </div>
                </div>
              </div>
            </el-card>
          </el-col>
        </el-row>
      </div>
    </div>

    <div style="margin-top: 30px">
      <div style="display: flex;justify-content: space-between;align-items: center">
        <div style="border-left: 5px solid #ff6700;padding-left: 7px;color:#303133; font-size: 12px;">
          <h1>热销商品</h1>
        </div>
        <div>
          <el-link href="/front/goods" :underline="false">查看更多>></el-link>
        </div>
      </div>
      <div>
        <el-row :gutter="20">
          <el-col :span="6" v-for="(item,index) in salesGoods" :key="index" style="margin-top: 10px">
            <!-- 修改了这行：同样加上了 @click.native 原生点击事件，用于跳转热销商品详情页 -->
            <el-card :body-style="{ padding: '0px' }" class="card-item" @click.native="goPage('/front/goodsDetail?id=' + item.id)">
              <img :src="item.cover" alt="" style="width: 100%;height: 200px">
              <div style="padding: 10px">
                <div style="margin-top: 3px;font-size: 13px">
                  {{item.name}}
                </div>
                <div style="margin-top: 5px;font-size: 11px;color: #909399;white-space: nowrap;overflow: hidden;text-overflow: ellipsis;">
                  {{item.descr}}
                </div>
                <div style="display: flex;justify-content: space-between;align-items: center;margin-top: 10px">
                  <div style="font-size: 20px;color: #FFA500;font-weight: 600">
                    ￥{{item.price}}
                  </div>
                  <div style="font-size:11px;color: #909399;">
                    累计热销：{{item.sales}}
                  </div>
                </div>
              </div>
            </el-card>
          </el-col>
        </el-row>
      </div>
    </div>
  </div>
</template>

<script>
export default {
  name: 'Home',
  data() {
    return {
      carousels: [],
      types: [],
      timeGoods: [],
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
    loadCarousel(){
      this.$request.get('/carousel/selectAll').then(res => {
        this.carousels = res.data
      })
    },
    loadType(){
      this.$request.get('/type/selectAll').then(res => {
        this.types = res.data
      })
    },
    loadTimeGoods(){
      this.$request.get('/goods/times').then(res => {
        this.timeGoods = res.data
      })
    },
    loadSaleGoods(){
      this.$request.get('/goods/sales').then(res => {
        this.salesGoods = res.data
      })
    },
    goPage(url){
      location.href = url
    }
  }
}
</script>

<style scoped>
.homeContainer{
  width: 70%;
  margin: 0 auto;
  min-height: 90vh;
}

.carousel-margin{
  margin: 10px 0;
  display: flex;
}

.carousel-img{
  width: 100%;
}

.type-item{
  padding: 0 30px;
  margin: 10px 0;
  height: 33px;
  line-height: 33px;
  display: flex;
  justify-content: space-between;
  align-items: center;
  font-size: 12px;
  color: #fff;
  cursor: pointer;
}

.type-item:hover{
  background-color: #ff6700;
}

.card-item:hover{
  cursor: pointer;
  transform: scale(1.03);
}
</style>