import ezdxf

doc = ezdxf.new()
msp = doc.modelspace()

# 幅1000mm × 高さ500mm の長方形
points = [
    (0, 0),
    (1000, 0),
    (1000, 500),
    (0, 500),
    (0, 0),
]
msp.add_lwpolyline(points)

doc.saveas("test_rectangle.dxf")
print("test_rectangle.dxf を作成しました")
