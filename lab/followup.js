// The follow-up keeps the earlier controls and measurements available in each tab.
let round=1, timedSeed='2026', frame=1, world='42', profile='long_burst', drive='all', gap='all';
const seeds=()=>['42','314','2026'].map(s=>[s,t('Seed ','种子 ')+s]);
function timedView(){
  title('01 / SLAM · CORRIDORS',t('Which robot maps more in one minute?','相同的 60 秒，谁能探明更多区域？'),
    t('Each robot selects reachable goals in a second world. Compare the change from its own starting grid.','在第二张走廊地图上，两种策略都从可达目标中选点。净增面积分别扣除各自起点的已知面积。'));
  group('runs',seeds(),timedSeed,v=>timedSeed=v);
  group('frame',[[0,t('Start','起点')],[1,t('60 seconds','第 60 秒')]],frame,v=>frame=v);
  const rows=['frontier','random'].map(p=>timed.find(r=>r.seed===timedSeed&&r.policy===p));
  mapCards(rows,[t('Frontier visibility','前沿可见度选点'),t('Random goal','随机可达目标')],frame,true);
  const [a,b]=rows, diff=a.net_known_m2-b.net_known_m2;
  note((diff>0?t('Frontier gained ','前沿选点多探明 '):t('Random gained ','随机选点多探明 '))+num(Math.abs(diff),4)+' m²'+t('.','。'),
    t('Frontier gained more per metre here (','这组中前沿选点每米探明的面积更大（')+num(a.m2_per_m,3)+' vs '+num(b.m2_per_m,3)+t(' m²/m). It gained more per minute in two of three pairs.',' m²/m），按分钟算只在三组中的两组领先。'),
    t('Snapshots use separate map frames. The latest available map can lag the clock. The full-minute totals include unfinished paths. Each seed has one pair of runs.','快照使用各自的地图坐标系，最近一帧可能稍早于计时终点。下方指标均为全程统计，含到时仍未走完的路段。每个种子只跑一对。'));
  links('ros2-turtlebot3-autonomous-robot','timed','timed-player');
}
function factorView(){
  title('02 / COORDINATION · LAYOUT 63',t('What narrowed the gap between robots?','什么让两台车靠得更近？'),
    t('Separate the 80–320 ms clearance delay from the 4 mm steering position offset. R2 and R3 pass closest.','分别开关 80–320 毫秒放行延迟和 4 毫米控制位置偏移。最近的一对是 R2 和 R3。'));
  group('worlds',seeds(),world,v=>world=v);
  const rows=['local','delay','offset','stress'].map(p=>factors.find(r=>r.world_seed===world&&r.policy===p));
  const names=[t('Neither','无干扰'),t('Delay','仅延迟'),t('Offset','仅偏移'),t('Both','延迟与偏移')];
  bars(rows.map((r,i)=>[names[i],r.min_body_gap_m*1000,num(r.R3_blocked_s)+' s',num(r.elapsed_s)+' s',['#007566','#007566','#375cac','#375cac'][i]]),
    [t('Condition','干扰条件'),t('Smallest body gap','最小车身净距'),t('R3 wait','R3 等待'),t('Fleet finish','全队完工')],'mm',110);
  const [a,b,c]=rows;
  note(t('Offset reduced clearance by ','偏移让最小净距减少 ')+num((a.min_body_gap_m-c.min_body_gap_m)*1000,3)+t(' mm.',' 毫米。'),
    t('Delay added ','延迟让 R3 多等了 ')+num(b.R3_blocked_s-a.R3_blocked_s)+t(' s to R3’s wait without changing the fleet finish time.',' 秒，全队完工时间不变。'),
    t('Each condition produced byte-identical telemetry across three seeds. Twelve runs gave four distinct traces. Delays are simulated and the stop guard still uses ground truth.','每个条件下，三个种子的遥测逐字节相同。12 次运行只产生了 4 条不同记录。延迟由程序注入，停车保护仍依赖仿真真值。'));
  links('multi-robot-task-allocation','factors','factors');
}
function switchView(){
  title('03 / SENSOR FUSION · SWITCHBACK',t('Can a second heading catch a faulty compass?','第二路航向能识别罗盘的连续错误吗？'),
    t('A second simulated compass can veto an update if the headings differ by more than 12°. Try corrupting both channels together.','两路模拟罗盘相差超过 12° 时，第二路可以否决更新。对照两路同时出错时的结果。'));
  dropdown('errors',t('After the gap','断流后'),[['long_burst',t('First 5 readings +75°','前五次 +75°')],['early_burst',t('First 3 readings +75°','前三次 +75°')],['clean',t('Noise only','仅噪声')]],profile,v=>profile=v);
  dropdown('drive',t('Drive','行驶记录'),[['all',t('All three','全部三趟')],...['701','702','703'].map(s=>[s,s])],drive,v=>drive=v);
  dropdown('gap',t('Gyro outage','陀螺仪断流'),[['all',t('All windows','全部窗口')],...['10','20','30'].map(v=>[v,v+'–'+(+v+10)+' s'])],gap,v=>gap=v);
  const data=switchback.filter(r=>r.profile===profile&&(drive==='all'||r.seed===drive)&&(gap==='all'||r.drop_start_s===gap));
  const names=[t('No compass','无罗盘'),t('Raw compass','直接融合'),t('4 confirmations','连续四次确认'),t('Independent veto','独立参照否决'),t('Shared fault','两路同时出错')];
  const rows=['imu_resume','compass','confirmed','independent','shared'].map((method,i)=>{
    const g=data.filter(r=>r.method===method), times=g.filter(r=>r.recovery_s!=='').map(r=>+r.recovery_s);
    return [names[i],med(g.map(r=>+r.post_position_rmse_m)),times.length+'/'+g.length,times.length?num(Math.max(...times))+' s':'—',['#718593','#375cac','#ab541e','#007566','#ab541e'][i]];
  });
  bars(rows,[t('Method','方法'),t('Median post-gap RMSE','断流后位置 RMSE 中位数'),t('Sustained','持续达标'),t('Slowest success','最慢达标耗时')],'m');
  note(t('Recovery can take most of the drive.','恢复可能要等到行程末段。'),
    t('The clock starts when the gyro outage ends. A successful run stays within 0.50 m and 10° through the end for at least two seconds. The last column excludes failures.','从断流结束开始计时。位置误差在 0.50 米内、航向误差在 10° 内，并保持到终点至少两秒才算达标。最后一列仅统计达标窗口。'),
    t('The rules were fixed before capture. Nine windows reuse three drives on one route. Both compasses are synthesized from simulation truth and independent noise.','规则在采集前已固定。九个窗口来自同一路线的三次行驶。两个罗盘均由仿真真值叠加独立噪声生成。'));
  links('robot-sensor-fusion','switchback','switchback-player');
}
