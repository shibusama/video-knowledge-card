# -*- coding: utf-8 -*-
"""火山方舟 Agent Plan Seedream 生图脚本
用法:
  python gen_ark.py --prompt "一只柴犬" [--size 2048x2048] [--out 输出目录] [--model doubao-seedream-5.0-lite]
环境变量: ARK_API_KEY (火山方舟 API Key)
"""
import os, sys, argparse, base64, datetime, urllib.request

PLAN_BASE = "https://ark.cn-beijing.volces.com/api/plan/v3"
DEFAULT_MODEL = "doubao-seedream-5.0-lite"

def main():
    p = argparse.ArgumentParser(description="Seedream 生图 via 火山方舟 Agent Plan")
    p.add_argument("--prompt", required=True, help="提示词")
    p.add_argument("--size", default="2048x2048", help="尺寸，默认 2048x2048")
    p.add_argument("--out", default=r"./outputs", help="输出目录")
    p.add_argument("--model", default=DEFAULT_MODEL, help=f"模型 ID，默认 {DEFAULT_MODEL}")
    args = p.parse_args()

    api_key = os.environ.get("ARK_API_KEY")
    if not api_key:
        print("ERROR: 未检测到 ARK_API_KEY 环境变量。")
        sys.exit(1)

    from openai import OpenAI
    client = OpenAI(api_key=api_key, base_url=PLAN_BASE)
    print(f"[Seedream] 模型={args.model} 尺寸={args.size}")
    print(f"[Seedream] 提示词: {args.prompt[:120]}{'...' if len(args.prompt)>120 else ''}")

    resp = client.images.generate(
        model=args.model,
        prompt=args.prompt,
        size=args.size,
        response_format="b64_json",
    )

    os.makedirs(args.out, exist_ok=True)
    ts = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    saved = []
    for i, item in enumerate(resp.data):
        if getattr(item, "b64_json", None):
            img_bytes = base64.b64decode(item.b64_json)
            path = os.path.join(args.out, f"seedream_{ts}_{i}.png")
            with open(path, "wb") as f:
                f.write(img_bytes)
            saved.append(path)
            print(f"[OK] 已保存: {path} ({len(img_bytes)//1024} KB)")
        elif getattr(item, "url", None):
            path = os.path.join(args.out, f"seedream_{ts}_{i}.png")
            urllib.request.urlretrieve(item.url, path)
            saved.append(path)
            print(f"[OK] 已保存(url): {path}")

    if not saved:
        print("WARN: 响应中没有图片数据:", resp)
    return 0

if __name__ == "__main__":
    sys.exit(main())
