# Report review lô ảnh CARLA

Kịch bản của lô: xem [SCENARIO.md](../SCENARIO.md). Mỗi ảnh điền 3 dòng; ảnh thứ hai vẽ [nhãn mô phỏng](../labels_carla/README.md). Cuối file viết tổng kết cho cả lô.

## 01. 0043cbf5.png

![0043cbf5.png](../data/class_pack/road/qc/rgb/0043cbf5.png)

![nhãn 0043cbf5.png](../labels_carla/overlay/0043cbf5.png)

- Hiện trạng: Chập tối, đèn đường sáng đều, mặt đường khô hoàn toàn, không thấy hạt mưa hay vũng nước dù S-01 yêu cầu mưa 42. Phố rộng 4 làn, nhà gạch cao tầng bên trái, nhà dân bên phải, không có xe nào khác lọt vào khung hình. Xe buýt trắng sọc xanh nằm ngang đường, chắn gần hết tầm nhìn, có một người đi bộ băng qua ngay trước bánh trước. Đúng ý tưởng S-01 nhưng sai phần thời tiết; xe buýt cao ~242 px, tức chỉ cách khoảng 5 m chứ không phải 10–12 m.
- Nhận xét nhãn: Box bus#1 (vis 0.99) sát thân xe nhưng bị kéo sang phải tới tận gương chiếu hậu nên dư ~30 px nền ở góc phải. Box person#3 (42×128, vis 1.0) sát người, mask tách rõ khỏi xe buýt. Có 14 actor (11 car, 3 person) bbox null vì bị che hoàn toàn; đúng là không thấy nên không thiếu nhãn. Giữ ảnh.
- Cần cải thiện kịch bản: Bật mưa thực sự: precipitation 42 → 70 và precipitation_deposits ≥ 50, wetness ≥ 60 để có vũng nước và phản chiếu. Đẩy xe buýt ra 10–12 m như kịch bản (spawn xa hơn hoặc dùng FOV hẹp hơn). Thêm xe con đang chạy ở làn đối diện.

## 02. 097fbf54.png

![097fbf54.png](../data/class_pack/road/qc/rgb/097fbf54.png)

![nhãn 097fbf54.png](../labels_carla/overlay/097fbf54.png)

- Hiện trạng: Đêm, có đèn đường phía sau, mặt đường hơi bóng ướt ở giữa làn nhưng vẫn không thấy mưa rơi. Bên phải là tường ốp đá chạy dọc đường, bên trái có cây thông. Cành cây thông che một phần nóc xe buýt. Người đi bộ băng qua ngay trước bánh sau xe buýt. Xe buýt chiếm gần 70% chiều ngang ảnh, quá gần so với kịch bản.
- Nhận xét nhãn: Bus#1 vis 0.94 do cành cây che phần nóc; mask đã khoét đúng chỗ cành cây nhưng box vẫn bao cả vùng bị che, chấp nhận được. Box bus kéo dài tới gương bên phải. Person#3 (48×145) sát. 39 actor bị che hoàn toàn (29 xe, 10 người), là ảnh có nhiều actor ẩn nhất lô; không có vật nào lộ ra mà thiếu nhãn.
- Cần cải thiện kịch bản: Giữ cây che nóc xe như một ca che khuất nhẹ. Tăng mưa và độ ướt để mặt đường có vệt phản chiếu đèn rõ. Lùi xe buýt ra xa ~10 m để người đi bộ không chiếm trọn khung giữa.

## 03. 1351ff43.png

![1351ff43.png](../data/class_pack/road/qc/rgb/1351ff43.png)

![nhãn 1351ff43.png](../labels_carla/overlay/1351ff43.png)

- Hiện trạng: Ngã tư rộng, có cột đèn đường và đèn tín hiệu đỏ phía sau, nhà kho/xưởng bên phải. Mặt đường khô và sáng, không thấy mưa. Người đi bộ đi qua giữa hai bánh xe buýt. Cảnh vắng, không có xe khác, trái với mật độ 40 xe.
- Nhận xét nhãn: Bus#1 vis 0.99 và person#3 vis 0.999, cả hai box sát vật. Chỉ có 5 car bị che hoàn toàn, không có người ẩn sau xe buýt. Không thấy vật nào thiếu nhãn. Giữ ảnh.
- Cần cải thiện kịch bản: Ở ngã tư nên cho thêm xe chờ đèn đỏ ở làn đối diện và xe rẽ, để đạt mật độ giao thông như kịch bản. Thêm mưa và đổi seed để có frame người đi bộ băng qua ở vạch kẻ đường.

## 04. 1ec8b76a.png

![1ec8b76a.png](../data/class_pack/road/qc/rgb/1ec8b76a.png)

![nhãn 1ec8b76a.png](../labels_carla/overlay/1ec8b76a.png)

- Hiện trạng: Đêm, đèn đường sáng, mặt đường ướt nhẹ có vệt phản chiếu đèn pha bên phải. Gốc cây to ở lề trái che đuôi xe buýt. Người đi bộ đứng sát gốc cây ở mép lề, phía trước đuôi xe buýt, chưa thực sự bước xuống đường. Bên phải có một xe con màu xanh đang chờ ở làn rẽ. Đây là một trong số ít ảnh có cả 3 lớp.
- Nhận xét nhãn: Bus#1 vis 0.93 do thân cây che; box vẫn bao cả phần bị che. Person#3 (44×123, vis 1.0) sát người. Car#16 (129×39, vis 1.0) box sát. 34 actor bị che hoàn toàn. Đủ nhãn, giữ ảnh.
- Cần cải thiện kịch bản: Giữ cảnh này làm ca "người xuất hiện từ chỗ khuất". Cho người bước hẳn xuống lòng đường ở các frame sau để mô hình học được cả ca người đang rời lề. Tăng mưa để vệt phản chiếu đèn pha rõ hơn.

## 05. 2b359456.png

![2b359456.png](../data/class_pack/road/qc/rgb/2b359456.png)

![nhãn 2b359456.png](../labels_carla/overlay/2b359456.png)

- Hiện trạng: Quảng trường có chậu hoa, nhà cao tầng bên phải. Mặt đường khô, ánh sáng chập tối. Xe buýt cực gần, box rộng 713 px chiếm 75% khung, khoảng 4 m chứ không phải 10–12 m. Người đi bộ đi qua ngay trước giữa thân xe.
- Nhận xét nhãn: Bus#1 vis 0.99 sát vật. Person#3 (46×156) sát. Car#4 có box 77×5 px, vis 0.012: chỉ là một vệt mỏng lộ ra dưới gầm xe buýt, nên lọc khỏi tập train. 9 actor ẩn hoàn toàn.
- Cần cải thiện kịch bản: Đặt ngưỡng lọc nhãn: bỏ box có visibility < 0.1 hoặc chiều cao < 10 px. Lùi xe buýt ra 10–12 m. Thêm mưa để thấy mặt đường lát gạch bên phải bị ướt.

## 06. 316d1bd3.png

![316d1bd3.png](../data/class_pack/road/qc/rgb/316d1bd3.png)

![nhãn 316d1bd3.png](../labels_carla/overlay/316d1bd3.png)

- Hiện trạng: Khu dân cư có nhà mái đỏ bên phải, tường rào và đèn đường bên trái. Trời tối hơn các ảnh khác (độ sáng trung bình ~73/255) nhưng mặt đường vẫn khô. Người đi bộ băng qua ngay trước bánh trước. Không có xe nào khác.
- Nhận xét nhãn: Bus#1 vis 0.985 sát thân xe; box dư phần gương bên phải. Person#3 (44×138) sát. 10 actor ẩn. Đủ nhãn, giữ ảnh.
- Cần cải thiện kịch bản: Đúng chất "đêm" hơn các ảnh khác, nên giữ mức sáng này (sun altitude −8° hoặc thấp hơn). Thêm mưa và mây dày để bầu trời không còn xám trơn. Cho thêm xe đỗ dọc lề đường dân cư.

## 07. 3c3a5540.png

![3c3a5540.png](../data/class_pack/road/qc/rgb/3c3a5540.png)

![nhãn 3c3a5540.png](../labels_carla/overlay/3c3a5540.png)

- Hiện trạng: Phố có nhà gạch đỏ bên phải, cây và cột đèn tín hiệu bên trái. Mặt đường có vệt sáng đỏ phản chiếu dưới gầm xe buýt nhưng phần còn lại khô. Bên trái có một xe con xanh đang đỗ/chờ. Người đi bộ băng qua trước bánh trước.
- Nhận xét nhãn: Bus#1 vis 0.99. Person#3 (38×119) sát. Car#12 (207×71, vis 0.94) box sát. Car#7 vis 0.18, box 82×18 chỉ là phần lộ dưới gầm xe buýt: khó nhận diện, nên đánh dấu ignore hoặc lọc. 10 actor ẩn.
- Cần cải thiện kịch bản: Giữ xe con bên trái để có ca xe đi cùng chiều. Tăng mưa để cả mặt đường ướt chứ không chỉ một vệt dưới gầm xe. Lọc box có vis < 0.2 như car#7.

## 08. 40394169.png

![40394169.png](../data/class_pack/road/qc/rgb/40394169.png)

![nhãn 40394169.png](../labels_carla/overlay/40394169.png)

- Hiện trạng: Cảnh nằm trong đường hầm/gầm cầu có trụ bê tông bên trái, tường gạch men trắng bên phải, đèn huỳnh quang trên trần. Mặt đường có nhiều vũng nước phản chiếu, nhưng trong hầm thì không có mưa, nên không khớp S-01. Người đi bộ đi trước đuôi xe buýt.
- Nhận xét nhãn: Bus#1 vis 0.99 sát. Person#3 (49×138) chồng lên đuôi xe buýt nhưng mask tách đúng. Car#2 box 38×9, vis 0.03 dưới gầm xe: nên lọc. 18 actor ẩn.
- Cần cải thiện kịch bản: Loại vị trí spawn trong hầm/gầm cầu khỏi kịch bản mưa vì vũng nước trong hầm là phi thực tế. Nếu muốn giữ ca hầm thì tách thành kịch bản riêng không mưa.

## 09. 4cdef839.png

![4cdef839.png](../data/class_pack/road/qc/rgb/4cdef839.png)

![nhãn 4cdef839.png](../labels_carla/overlay/4cdef839.png)

- Hiện trạng: Khu chung cư có cục nóng điều hòa trên tường, cột gạch bên phải. Mặt đường khô, ánh sáng chập tối khá sáng (~103/255), không thấy mưa. Người đi bộ băng qua trước bánh trước.
- Nhận xét nhãn: Bus#1 vis 0.99, box sát và có dư gương phải. Person#3 (43×133) sát. 6 actor ẩn. Đủ nhãn, giữ ảnh.
- Cần cải thiện kịch bản: Hạ độ sáng (sun altitude −8° → −15°) và bật mưa để đúng "đêm mưa". Thêm người đi bộ trên vỉa hè bên phải để cảnh không chỉ có một người.

## 10. 506e3c94.png

![506e3c94.png](../data/class_pack/road/qc/rgb/506e3c94.png)

![nhãn 506e3c94.png](../labels_carla/overlay/506e3c94.png)

- Hiện trạng: Đường cong ở khu ngoại ô, có bãi cỏ và nhà gỗ hai bên. Trời tối (~70/255), mặt đường khô. Xe buýt nằm chéo theo khúc cua chứ không vuông góc với hướng xe như kịch bản. Người đi bộ băng qua trước bánh sau.
- Nhận xét nhãn: Bus#1 vis 0.98, box dư phần gương phải (tới x≈726). Person#3 (45×129) sát. 3 actor ẩn. Không thiếu nhãn.
- Cần cải thiện kịch bản: Giữ ảnh này vì góc xe buýt chéo giúp đa dạng hướng nhìn. Có thể ghi chú lại là S-01 cần thêm biến thể yaw ±20° thay vì luôn nằm ngang. Bật mưa.

## 11. 5b7d2bfe.png

![5b7d2bfe.png](../data/class_pack/road/qc/rgb/5b7d2bfe.png)

![nhãn 5b7d2bfe.png](../labels_carla/overlay/5b7d2bfe.png)

- Hiện trạng: Đường rộng có cột đèn đường hai bên, tường gạch và cây bên phải. Mặt đường khô, có quầng sáng đèn đường. Người đi bộ băng qua trước bánh trước. Hầu như không có xe khác (chỉ 1 actor ẩn).
- Nhận xét nhãn: Bus#1 vis 0.99, person#3 (38×115) sát. Không có xe nào khác trong ảnh. Đủ nhãn.
- Cần cải thiện kịch bản: Tăng mật độ: chỉ có 1 actor khác trong toàn cảnh là quá vắng so với 40 xe, 20 người. Kiểm tra lại traffic manager có spawn đủ xe quanh vị trí này không.

## 12. 6274601d.png

![6274601d.png](../data/class_pack/road/qc/rgb/6274601d.png)

![nhãn 6274601d.png](../labels_carla/overlay/6274601d.png)

- Hiện trạng: Phố chung cư ban công cong, cửa cuốn bên phải. Mặt đường hơi bóng nhưng không có mưa. Xe buýt rất gần (box 680×302), chiếm gần hết khung. Người đi bộ đi qua ngay trước bánh sau.
- Nhận xét nhãn: Bus#1 vis 0.98, person#3 (52×146) sát. 34 actor ẩn (21 xe, 13 người) bị xe buýt che hết, nên ảnh không có vật nào khác nhãn. Đủ nhãn.
- Cần cải thiện kịch bản: Lùi xe buýt ra 10–12 m để nhìn thấy được một phần xe/người phía sau, đúng ý "có thêm người khuất sau xe buýt".

## 13. 659549ba.png

![659549ba.png](../data/class_pack/road/qc/rgb/659549ba.png)

![nhãn 659549ba.png](../labels_carla/overlay/659549ba.png)

- Hiện trạng: Đêm, đèn đường và một đèn pha chiếu chói lên tường đá bên phải. Mặt đường hơi ướt. Phía sau đuôi xe buýt bên trái có một xe nhỏ ló ra. Người đi bộ băng qua trước bánh trước.
- Nhận xét nhãn: Bus#1 vis 0.99, person#3 (36×113) sát. Car#17 (23×29, vis 0.27) chỉ còn ~1 góc nhìn thấy, gần ngưỡng 20×20 px. Car#2 (80×6, vis 0.03) chỉ là vệt dưới gầm: lọc. 24 actor ẩn.
- Cần cải thiện kịch bản: Giữ car#17 làm ca vật bị che nhiều nhưng gắn cờ occluded. Giảm cường độ đèn pha trên tường (vùng cháy sáng) hoặc đổi vị trí spawn.

## 14. 6b3f55f3.png

![6b3f55f3.png](../data/class_pack/road/qc/rgb/6b3f55f3.png)

![nhãn 6b3f55f3.png](../labels_carla/overlay/6b3f55f3.png)

- Hiện trạng: Đêm, đèn đường, tường đá bên phải, cây và cột đèn bên trái. Mặt đường khô. Có một xe con xám ở làn rẽ bên phải. Người đi bộ băng qua trước bánh sau.
- Nhận xét nhãn: Bus#1 vis 0.99 sát. Person#3 (48×140) sát. Car#14 (181×59, vis 0.97) box sát, bị cắt ở mép phải ảnh. 30 actor ẩn. Đủ nhãn.
- Cần cải thiện kịch bản: Cảnh tốt vì có cả ba lớp. Nên tăng mưa để đường ướt. Cảnh tường đá này lặp lại ở ảnh 02, 13, 15, 30, nên đổi seed/spawn point để đa dạng nền.

## 15. 72f550e0.png

![72f550e0.png](../data/class_pack/road/qc/rgb/72f550e0.png)

![nhãn 72f550e0.png](../labels_carla/overlay/72f550e0.png)

- Hiện trạng: Lại là đoạn đường có tường đá bên phải như ảnh 02, 13. Mặt đường giữa làn có vệt bóng ướt. Người đi bộ đứng sát đầu xe buýt, nửa người chồng lên đầu xe. Không có xe khác thấy được.
- Nhận xét nhãn: Bus#1 vis 0.98. Person#3 (38×122) sát. 41 actor ẩn: nhiều nhất lô, toàn bộ giao thông bị xe buýt che. Đủ nhãn với những gì thấy.
- Cần cải thiện kịch bản: Đổi vị trí đặt xe buýt để không lặp nền tường đá. Cho người đi bộ ló ra từ đầu xe buýt theo nhiều mức (1/4, 1/2 thân người) để có ca che khuất thật.

## 16. 8a6f0943.png

![8a6f0943.png](../data/class_pack/road/qc/rgb/8a6f0943.png)

![nhãn 8a6f0943.png](../labels_carla/overlay/8a6f0943.png)

- Hiện trạng: Phố có nhà gạch cũ bên trái, công viên với ghế băng, thùng rác, bụi cây bên phải. Mặt đường khô. Có hai người: người chính băng qua trước bánh trước, và một người phụ nữ khác đứng trên vỉa hè bên phải.
- Nhận xét nhãn: Bus#1 vis 0.98, box dư gương phải. Person#3 (48×145) và person#7 (53×187) đều vis 1.0, box sát. Đủ nhãn. Đây là ảnh hiếm có người thứ hai với ngoại hình khác.
- Cần cải thiện kịch bản: Giữ ảnh. Nên tăng số người đi bộ trên vỉa hè (kịch bản cho 20 người) như ở ảnh này. Thêm mưa.

## 17. 8ebd5b5d.png

![8ebd5b5d.png](../data/class_pack/road/qc/rgb/8ebd5b5d.png)

![nhãn 8ebd5b5d.png](../labels_carla/overlay/8ebd5b5d.png)

- Hiện trạng: Đường rộng, tường gạch và nhà mái ngói bên phải. Mặt đường khô, chập tối. Xe buýt rất gần (~4 m), người đi bộ băng qua trước bánh sau. Chỉ có 1 actor khác trong toàn cảnh.
- Nhận xét nhãn: Bus#1 vis 0.98, box kéo tới gương phải (x≈794). Person#3 (53×148) sát. Đủ nhãn.
- Cần cải thiện kịch bản: Tăng mật độ xe và người. Lùi xe buýt ra xa. Bật mưa.

## 18. 96ed17c4.png

![96ed17c4.png](../data/class_pack/road/qc/rgb/96ed17c4.png)

![nhãn 96ed17c4.png](../labels_carla/overlay/96ed17c4.png)

- Hiện trạng: Đường có mũi tên quay đầu trên mặt đường, hàng rào gỗ trắng và bụi cây bên phải. Mặt đường khô. Xe buýt rất gần (box 726×292). Người đi bộ băng qua giữa thân xe.
- Nhận xét nhãn: Bus#1 vis 0.99, box dư gương phải. Person#3 (52×163) sát. 26 actor ẩn. Đủ nhãn.
- Cần cải thiện kịch bản: Lùi xe buýt ra 10–12 m và thêm mưa. Có thể thêm xe đang quay đầu để tận dụng vị trí có mũi tên quay đầu.

## 19. 9aa52ae6.png

![9aa52ae6.png](../data/class_pack/road/qc/rgb/9aa52ae6.png)

![nhãn 9aa52ae6.png](../labels_carla/overlay/9aa52ae6.png)

- Hiện trạng: Ngã tư có đèn tín hiệu đỏ, dãy nhà phố gạch đỏ hai bên. Mặt đường có vài vệt nước đọng. Người đi bộ đứng ngay vạch dừng, trước bánh sau. Không có xe khác chờ đèn đỏ dù đang ở ngã tư.
- Nhận xét nhãn: Bus#1 vis 0.99 sát. Person#3 box 27×126, hẹp vì người đang nhìn nghiêng; vẫn sát. 4 actor ẩn. Đủ nhãn.
- Cần cải thiện kịch bản: Thêm xe chờ đèn đỏ quanh ngã tư. Tăng mưa cho đều mặt đường.

## 20. a126bc19.png

![a126bc19.png](../data/class_pack/road/qc/rgb/a126bc19.png)

![nhãn a126bc19.png](../labels_carla/overlay/a126bc19.png)

- Hiện trạng: Dưới đường ray trên cao, nhà phố cũ, cột bê tông. Mặt đường khô, chập tối. Cửa sổ xe buýt sáng do đèn trong xe. Người đi bộ băng qua trước bánh trước.
- Nhận xét nhãn: Bus#1 vis 0.99. Person#3 (41×128) sát. 14 actor ẩn. Đủ nhãn.
- Cần cải thiện kịch bản: Dưới đường ray trên cao thì mưa bị che một phần, cần kiểm tra xem có hợp lý không. Đổi sang đoạn đường hở trời để mưa rõ hơn.

## 21. a3cc7d29.png

![a3cc7d29.png](../data/class_pack/road/qc/rgb/a3cc7d29.png)

![nhãn a3cc7d29.png](../labels_carla/overlay/a3cc7d29.png)

- Hiện trạng: Ngã tư dưới đường ray trên cao, nhà gỗ bên trái, cột điện bên phải. Mặt đường hơi bóng. Bên trái có một xe con xanh bị đuôi xe buýt che một phần. Người đi bộ băng qua trước bánh sau.
- Nhận xét nhãn: Bus#1 vis 0.98. Person#3 (54×154) sát. Car#4 (129×77, vis 0.58) box sát phần nhìn thấy, giữ và gắn cờ occluded. Car#2 có box 6×2 px, vis 0.001: lọc ngay vì quá nhỏ.
- Cần cải thiện kịch bản: Giữ car#4 làm ca che khuất một nửa. Bỏ box có kích thước < 20×20 px như car#2.

## 22. aa16401a.png

![aa16401a.png](../data/class_pack/road/qc/rgb/aa16401a.png)

![nhãn aa16401a.png](../labels_carla/overlay/aa16401a.png)

- Hiện trạng: Cảnh trong hầm có trụ bê tông bên trái, tường gạch men trắng và đèn huỳnh quang. Trụ che đuôi xe buýt. Không có mưa vì trong hầm, nên không khớp S-01. Người đi bộ đi trước bánh trước.
- Nhận xét nhãn: Bus#1 vis 0.86 do trụ che; box vẫn bao vùng bị che. Person#3 (44×137) sát. 19 actor ẩn. Đủ nhãn.
- Cần cải thiện kịch bản: Lọc các spawn point trong hầm khỏi S-01, hoặc chuyển sang một kịch bản hầm riêng.

## 23. b5167bd2.png

![b5167bd2.png](../data/class_pack/road/qc/rgb/b5167bd2.png)

![nhãn b5167bd2.png](../labels_carla/overlay/b5167bd2.png)

- Hiện trạng: Dưới đường ray trên cao, ghế băng và bụi cây bên trái, cửa kính nhà bên phải. Sáng nhất lô (~114/255), không giống đêm. Mặt đường bóng nhẹ. Người đi bộ băng qua giữa thân xe.
- Nhận xét nhãn: Bus#1 vis 0.98, box dư gương phải. Person#3 (49×153) sát. Bên phải có một cột chắn/vật ở mép ảnh không phải lớp cần nhãn. Đủ nhãn.
- Cần cải thiện kịch bản: Giảm độ sáng hoặc đổi vị trí khỏi chỗ đèn đường tập trung. Bật mưa.

## 24. ba18d40f.png

![ba18d40f.png](../data/class_pack/road/qc/rgb/ba18d40f.png)

![nhãn ba18d40f.png](../labels_carla/overlay/ba18d40f.png)

- Hiện trạng: Bãi đỗ xe ngầm, một trụ bê tông lớn che khúc giữa xe buýt, chia xe thành hai mảng. Tối (~51/255). Người đi bộ đi ngay trước trụ, gần như hòa vào bóng tối của trụ. Không có mưa vì trong nhà.
- Nhận xét nhãn: Bus#1 vis 0.66, thấp nhất lô; mask chia đúng hai mảng nhưng box vẫn bao cả phần trụ, nên box không còn sát phần nhìn thấy. Person#3 (53×150, vis 1.0) nhưng rất tối, tương phản kém. Giữ làm ca khó, nhưng cần ghi chú.
- Cần cải thiện kịch bản: Đây là ca che khuất tốt nhưng sai bối cảnh (trong nhà). Tái tạo ca "trụ/cột che xe buýt" ở đường ngoài trời có mưa.

## 25. cac46a37.png

![cac46a37.png](../data/class_pack/road/qc/rgb/cac46a37.png)

![nhãn cac46a37.png](../labels_carla/overlay/cac46a37.png)

- Hiện trạng: Đêm thật sự (~40/255), mây mù, ánh đèn đường vàng. Người đi bộ băng qua trên vạch kẻ đường. Phía sau đầu xe buýt có một xe con đỏ bật đèn pha. Mặt đường có vệt phản chiếu đỏ. Ảnh khớp S-01 nhất lô.
- Nhận xét nhãn: Bus#1 vis 0.99. Person#3 (33×117) sát. Car#6 (57×36, vis 0.46) box sát phần thấy, giữ và gắn occluded. Car#2 box 3×3 px, vis 0.002: lọc.
- Cần cải thiện kịch bản: Dùng ảnh này làm mẫu chuẩn cho S-01. Tăng mưa nhẹ để thấy hạt mưa trong quầng đèn pha. Tạo thêm nhiều frame có vạch kẻ đường.

## 26. d5f2d73a.png

![d5f2d73a.png](../data/class_pack/road/qc/rgb/d5f2d73a.png)

![nhãn d5f2d73a.png](../labels_carla/overlay/d5f2d73a.png)

- Hiện trạng: Dưới đường ray trên cao, nhà gạch bên phải. Mặt đường có vết nước loang. Người đi bộ băng qua trước bánh trước. Xa phía bên trái có một xe nhỏ.
- Nhận xét nhãn: Bus#1 vis 0.99, box dư gương phải. Person#3 (48×146) sát. Car#4 box chỉ 9×4 px dù vis 1.0: quá xa, dưới ngưỡng 20×20, nên lọc.
- Cần cải thiện kịch bản: Đặt ngưỡng kích thước tối thiểu cho nhãn. Đổi sang đường hở trời để mưa rõ hơn.

## 27. dc597ecd.png

![dc597ecd.png](../data/class_pack/road/qc/rgb/dc597ecd.png)

![nhãn dc597ecd.png](../labels_carla/overlay/dc597ecd.png)

- Hiện trạng: Tối nhất lô (~31/255). Đường hẹp, bên trái là bức tường tối che đuôi xe buýt, bên phải là tường đá. Người đi bộ ở mép trái, đứng ngay chỗ tường che, gần như khuất trong bóng tối. Mặt đường có vệt phản chiếu đèn. Ca khó, gần đúng S-01.
- Nhận xét nhãn: Bus#1 vis 0.80 do tường che. Person#3 (29×131, vis 1.0) box sát, nhưng ảnh rất tối nên người khó thấy bằng mắt. 12 actor ẩn. Giữ ảnh làm ca khó.
- Cần cải thiện kịch bản: Giữ ảnh. Thêm vài frame người đã bước ra khỏi chỗ tường che một nửa và một hẳn, để có chuỗi người xuất hiện từ chỗ khuất.

## 28. e04b23dc.png

![e04b23dc.png](../data/class_pack/road/qc/rgb/e04b23dc.png)

![nhãn e04b23dc.png](../labels_carla/overlay/e04b23dc.png)

- Hiện trạng: Phố chung cư, cửa cuốn bên phải. Mặt đường khô. Có hai người: người chính đứng sát đầu xe buýt, một người đàn ông áo kẻ ô đứng trên vỉa hè bên phải.
- Nhận xét nhãn: Bus#1 vis 0.98. Person#3 (53×152) sát. Person#29 (40×92, vis 0.999) box sát. 35 actor ẩn. Đủ nhãn.
- Cần cải thiện kịch bản: Giữ ảnh vì có người thứ hai với ngoại hình khác. Bật mưa và cho thêm người trên vỉa hè.

## 29. e2d4c819.png

![e2d4c819.png](../data/class_pack/road/qc/rgb/e2d4c819.png)

![nhãn e2d4c819.png](../labels_carla/overlay/e2d4c819.png)

- Hiện trạng: Ngã tư rộng, có đèn tín hiệu và cột đèn, cây bên trái, cột trắng bên phải. Mặt đường khô, ánh đèn tạo quầng sáng. Người đi bộ băng qua trước bánh sau.
- Nhận xét nhãn: Bus#1 vis 0.98, box sát. Person#3 (40×131) sát. 10 actor ẩn. Đủ nhãn.
- Cần cải thiện kịch bản: Thêm xe chờ đèn ở ngã tư. Bật mưa.

## 30. f49a4e3a.png

![f49a4e3a.png](../data/class_pack/road/qc/rgb/f49a4e3a.png)

![nhãn f49a4e3a.png](../labels_carla/overlay/f49a4e3a.png)

- Hiện trạng: Lại đoạn đường tường đá bên phải như ảnh 02, 13, 14, 15. Đèn pha chiếu chói lên tường (vùng cháy sáng). Mặt đường khô. Người đi bộ băng qua trước bánh trước.
- Nhận xét nhãn: Bus#1 vis 0.98. Person#3 (38×117) sát. Car#2 (81×11, vis 0.094) chỉ là phần lộ dưới gầm xe buýt: lọc. 34 actor ẩn.
- Cần cải thiện kịch bản: Đổi vị trí spawn để không lặp nền tường đá. Giảm đèn pha trên tường.

## Tổng kết cả lô

- 3 vấn đề lặp lại nhiều nhất:
  1. **Không có mưa thật.** Cả 30 ảnh không thấy hạt mưa. Đa số mặt đường khô (01, 03, 05, 06, 09, 11, 17, 18, 29…), chỉ vài ảnh có vệt ướt hoặc vũng nước. Vài ảnh lại có vũng nước trong hầm (08, 22, 24), là phi thực tế. Độ sáng trung bình 31–114/255: phần lớn trông như chạng vạng, chỉ 25 và 27 thật sự là đêm.
  2. **Thiếu đa dạng.** Người chính là cùng một mẫu nhân vật (áo liền quần màu be) ở cả 30 ảnh, luôn đi từ trái sang phải. Xe buýt luôn là một mẫu trắng sọc xanh, nằm ngang và cách khoảng 4–6 m (box cao 216–316 px), gần hơn 10–12 m yêu cầu. Nền tường đá lặp lại ở 02, 13, 14, 15, 30. Giao thông gần như vắng: chỉ 6/30 ảnh có xe con nhìn thấy rõ, và chỉ 2 ảnh (16, 28) có người thứ hai.
  3. **Nhãn cần lọc.** Có 7 box car rất nhỏ hoặc gần như bị che hết (05 car#4, 07 car#7, 08 car#2, 13 car#2, 21 car#2, 25 car#2, 30 car#2; vis ≤ 0.18, nhiều cái chỉ cao 2–11 px) và một xe quá xa (26 car#4, 9×4 px). Box xe buýt thường bị kéo tới gương chiếu hậu bên phải. Khi xe buýt bị che giữa thân (24, vis 0.66), box vẫn bao cả phần bị che.
- Tình huống còn thiếu: mưa to có hạt mưa và mặt đường phản chiếu; người ló ra từ sau xe buýt theo nhiều mức (1/4, 1/2 thân người); trẻ em, người cầm ô, người mặc áo mưa, người đi xe máy; người đi từ phải sang trái hoặc chạy; xe buýt ở xa 10–12 m hoặc đặt chéo; giao thông đông với xe đối diện bật đèn pha; sương mù, ngược sáng.
- Đề xuất kịch bản cho lần chạy sau:
  - Thời tiết: precipitation 42 → 70–90, precipitation_deposits ≥ 50, wetness ≥ 60, fog 12 → 20–30; sun altitude −8° → −15° để đúng đêm.
  - Vị trí: đặt xe buýt cách 10–12 m, yaw thay đổi ±20°. Loại các spawn point trong hầm, bãi xe ngầm, gầm đường ray. Đổi nhiều seed/bản đồ (Town03, Town05, Town10) để nền không lặp.
  - Người: random mẫu walker trong ≥ 10 blueprint, có trẻ em; random hướng đi và tốc độ (đi bộ/chạy); cho 1–3 người khuất sau xe buýt rồi ló ra dần.
  - Giao thông: kiểm tra traffic manager để thực sự có ~40 xe quanh camera, có xe đối diện bật đèn.
  - Nhãn: tự động bỏ box có visibility < 0.2 hoặc nhỏ hơn 20×20 px; tính box xe buýt không gồm gương; với vật bị che giữa thân thì xuất box theo phần nhìn thấy hoặc gắn cờ occluded.
