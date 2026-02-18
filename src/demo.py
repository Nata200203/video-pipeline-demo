from pipeline.structure import VideoItem, VideoProject

def main():
    project = VideoProject(
        theme="Demo Video",
        items=[
            VideoItem("Item Exemplo 1", 10.0, ["img1.jpg"]),
            VideoItem("Item Exemplo 2", 12.0, ["img2.jpg"]),
        ]
    )

    print("Pipeline demonstrativo criado com sucesso.")
    print(project)

if __name__ == "__main__":
    main()
