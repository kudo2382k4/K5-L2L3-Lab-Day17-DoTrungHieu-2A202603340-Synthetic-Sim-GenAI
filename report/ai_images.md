# Ảnh sinh bằng AI

- Model / công cụ: **Realistic Vision V5.1** (`SG161222/Realistic_Vision_V5.1_noVAE`, một bản Stable Diffusion 1.5 tinh chỉnh cho ảnh chụp thật, giấy phép CreativeML OpenRAIL-M), VAE `stabilityai/sd-vae-ft-mse`, thư viện `diffusers`, chạy trên Google Colab GPU T4. Thông số: 768×432, 30 bước, scheduler DPM++ 2M Karras, guidance 6.5, seed cố định `1700 + 100 × nhóm + số thứ tự` (ví dụ g2_04 dùng seed 1904). Script: [`scripts/gen_ai_colab.py`](../scripts/gen_ai_colab.py). Model, prompt và seed của từng ảnh nằm trong [`ai_images/provenance.json`](../ai_images/provenance.json); trường `kept` cho biết ảnh có được giữ hay không.
- Prompt (ghi các prompt đã dùng): mỗi prompt gồm phần chung về phong cách + phần riêng của nhóm, và dùng chung một negative prompt.
  - Phần chung: `dashcam photo, view from car windshield, eye level, realistic, photograph, 35mm, natural colors`
  - Negative: `cartoon, illustration, painting, 3d render, anime, deformed, distorted, disfigured, extra limbs, extra wheels, melted car, duplicate, blurry, watermark, text, logo, aerial view, top-down view`
  - G1: `Vietnamese residential street, a parked city bus at the curb, a small child stepping out from behind the bus into the road, motorbikes parked, daytime`
  - G2: `Hanoi street at night, heavy rain, a pedestrian with umbrella crossing the road in front of the car, wet road reflections of street lights, cars ahead with tail lights`
  - G3: `narrow Vietnamese alley in daytime, parked cars along the side, people walking, small shops, electric wires overhead`
  - G4: `Vietnamese road in dense fog, a bus and cars ahead with headlights on, a person standing on the roadside, low visibility`
  - G5: `crowded Vietnamese city street at rush hour, buses, cars and pedestrians, Ho Chi Minh City, evening traffic`

  So với prompt gợi ý trong SCENARIO, tôi thêm phần chung về phong cách và negative prompt để ảnh giống ảnh chụp thật hơn và giữ góc nhìn từ xe. Prompt từng nhóm cũng được thêm chi tiết: G2 có người cầm ô và đèn hậu, G3 có dây điện, G5 nêu TP.HCM. Không thêm nhóm mới.
- Số ảnh sinh ra: **40** (8 ảnh × 5 nhóm). Số ảnh giữ lại: **26**, đã loại **14**.

  | Nhóm | Giữ | Loại và lý do |
  |---|---|---|
  | G1 | 5: g1_02, 04, 05, 06, 07 | 3. g1_01: có tay lái xe máy chắn trước, không phải góc dashcam ô tô, không có xe buýt. g1_03: không có xe buýt. g1_08: ảnh bị lồng khung cửa sổ giả. |
  | G2 | 5: g2_01, 04, 05, 06, 08 | 3. g2_02, g2_03: camera gần sát mặt đường, gần như không có người hoặc xe rõ ràng. g2_07: người cầm hai chiếc ô chồng lên nhau (biến dạng). |
  | G3 | 6: g3_01 → g3_06 | 2. g3_07, g3_08: gần như không có người, cảnh lặp lại các ảnh đã giữ. |
  | G4 | 4: g4_03, 04, 07, 08 | 4. g4_01, 02, 05, 06: đường sương mù trống, không có xe hay người dù prompt yêu cầu. |
  | G5 | 6: g5_02, 04, 05, 06, 07, 08 | 2. g5_01: ảnh có viền trắng như ảnh in. g5_03: khung đen dày và mờ, xe bị nhân bản. |

- Gán nhãn: 26 ảnh có **206 box** (104 `car`, 96 `person`, 6 `bus`), trong đó 23 box bật `occluded`. Cách làm:
  - Gán nháp bằng detector Faster R-CNN ResNet50-FPN v2 (COCO, torchvision). Gộp `car` và `truck` thành `car`, bỏ `motorcycle` và `bicycle`. Người đang lái xe hai bánh vẫn giữ là `person`.
  - Bỏ vật nhỏ hơn khoảng 20×20 px.
  - Rà tay từng ảnh:
    - Xóa box `car` mà detector nhầm với táp-lô xe mình (gặp ở hầu hết ảnh G4 và G5).
    - Xóa box trùng trong đám đông.
    - Sửa nhãn ở g2_05: người cầm ô bị gán `car`, nhóm người đi xe máy cầm ô bị gán một box `car` chung, đã tách thành 2 box `person`.
    - Bật `occluded` cho xe đỗ nối đuôi nhau và người bị xe che.
  - g4_07 không có box nào: chiếc xe duy nhất trong sương chỉ khoảng 8 px.
  - File nhãn: [`ai_images/boxes.xml`](../ai_images/boxes.xml), mở lại bằng `python scripts/label_ai.py --resume ai_images/boxes.xml`.
- Lỗi thường gặp ở ảnh AI:
  - **Không theo đúng kịch bản chính.** Không ảnh G1 nào có trẻ em bước ra từ sau xe buýt: model vẽ xe buýt và đường phố nhưng bỏ qua đứa trẻ. G4 có 4/8 ảnh trống trơn, không có xe buýt hay người bên đường. Đây là ca hiếm mà CARLA làm được còn SD 1.5 thì không.
  - **Góc camera sai.** G2 hay đặt camera sát mặt đường để lấy phản chiếu, không phải ở độ cao kính chắn gió. Ở G4 và G5, táp-lô và vô-lăng chiếm 1/3 ảnh. Một ảnh G1 còn vẽ tay lái xe máy.
  - **Vật thể bị méo khi ở xa hoặc đông.** Người trong đám đông G2, G5 chỉ là bóng mờ không rõ tay chân. Xe ở xa bị nhân bản hoặc dính vào nhau. Xe buýt G1 lẫn giữa xe buýt to, xe khách nhỏ và xe tải chở khách.
  - **Chữ trên biển hiệu vô nghĩa** (giống tiếng Việt nhưng sai), và thiếu xe máy trong khi đường phố Việt Nam phải đầy xe máy.
  - **Mưa trông như tranh.** Phản chiếu rất đẹp nhưng không thấy hạt mưa, mặt đường như mặt hồ, màu neon bão hòa quá mức.
- So với ảnh CARLA, ảnh AI hơn gì và kém gì:
  - **Hơn:**
    - Trông thật hơn hẳn (ánh sáng, vật liệu, phản chiếu), đúng bối cảnh Việt Nam: nhà ống, dây điện, biển hiệu, người đi xe máy.
    - Đa dạng hơn: mỗi ảnh một người khác nhau, còn CARLA dùng một mẫu người cho cả 30 ảnh.
    - Có những điều kiện mà lô CARLA thiếu: mưa thực sự với mặt đường ướt (G2), sương mù (G4), giao thông đông (G5).
    - Sinh nhanh, không cần dựng bản đồ.
  - **Kém:**
    - **Không có nhãn sẵn.** Phải gán box (detector + sửa tay), có thể sai ở người nhỏ, mờ. CARLA thì có nhãn chính xác tới pixel kèm visibility, instance mask, và biết cả vật bị che hoàn toàn.
    - **Không điều khiển được** vị trí, khoảng cách, số lượng vật: không ép được tình huống "trẻ em ló ra từ sau xe buýt" là ca quan trọng nhất.
    - Không lặp lại chính xác một cảnh với tham số khác (chỉ đổi seed là đổi cả cảnh).
    - Có lỗi hình học và vật thể biến dạng, phải lọc tay (loại 14/40 ảnh).
  - **Kết luận:** CARLA phù hợp cho các ca nguy hiểm cần điều khiển chính xác và nhãn đúng. Ảnh AI phù hợp để bổ sung độ đa dạng về bối cảnh, thời tiết và ngoại hình. Nên dùng kết hợp: ảnh AI có thể làm tham chiếu để chỉnh texture, thời tiết cho CARLA, hoặc dùng img2img từ ảnh CARLA để giữ được bố cục và nhãn.
