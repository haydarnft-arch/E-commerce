// node rendre.js <pays> : fabrique <pays>/plan.png
const {chromium}=require('playwright'),p=require('path').resolve(__dirname,process.argv[2]);
(async()=>{const b=await chromium.launch(),g=await b.newPage({viewport:{width:2400,height:1200}});await g.goto('file://'+p+'/dessin.html');await g.evaluate(()=>document.fonts.ready);await g.waitForTimeout(300);await g.screenshot({path:p+'/plan.png'});await b.close()})()
