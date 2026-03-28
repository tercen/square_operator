
def operator(ctx):
    df = ctx.input()
    df['value'] = df['value'] ** 2
    ctx.output(df)
